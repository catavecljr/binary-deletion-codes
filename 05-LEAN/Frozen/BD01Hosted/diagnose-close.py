"""Replay the last BD-01 joins on a hosted Linux runner under the pinned lake env."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import shlex
import shutil
import signal
import subprocess
import sys
import threading
import time


ROOT = Path(__file__).resolve().parent
WIDE = ROOT / "wide-bd01"


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def top_memory_mib():
    meminfo = Path("/proc/meminfo").read_text().splitlines()
    available = int(next(s for s in meminfo if s.startswith("MemAvailable:")).split()[1]) // 1024
    group = Path("/sys/fs/cgroup")
    if (group / "memory.max").is_file():
        limit = (group / "memory.max").read_text().strip()
        if limit != "max":
            spare = int(limit) - int((group / "memory.current").read_text())
            available = min(available, spare // (1024 * 1024))
    return max(1, min(9216, available * 2 // 3))


def restore_joins(previous, parts):
    package = previous / "root-joins.tar.zst"
    members = subprocess.check_output(["tar", "--zstd", "-tf", package], text=True).splitlines()
    if (json.loads((previous / "root-parts.json").read_bytes()) != parts
            or sorted(members) != sorted(name + ".olean" for name in parts)):
        raise ValueError("archived joins differ from the prepared manifest")
    for name in parts:
        record = json.loads((previous / (name + ".json")).read_bytes())
        source = WIDE / (name + ".lean")
        if record["returncode"] != 0 or hashlib.sha256(source.read_bytes()).hexdigest() != record["source_sha256"]:
            raise ValueError(f"unverified source or failed join: {name}")
    subprocess.run(["tar", "--zstd", "-xf", package, "-C", WIDE], check=True)


def system_snapshot():
    values = {}
    for path in ("/proc/meminfo", "/proc/self/limits", "/proc/self/cgroup",
                 "/proc/sys/kernel/core_pattern", "/proc/sys/vm/max_map_count",
                 "/sys/fs/cgroup/memory.current",
                 "/sys/fs/cgroup/memory.max", "/sys/fs/cgroup/memory.events",
                 "/sys/fs/cgroup/memory.swap.max", "/sys/fs/cgroup/memory.peak"):
        file = Path(path)
        if file.is_file():
            values[path] = file.read_text()
    return values


def sample_process(pid, stop, path):
    proc = Path("/proc") / str(pid)
    keys = {"VmPeak", "VmSize", "VmHWM", "VmRSS", "Threads", "FDSize"}
    with path.open("w", encoding="utf-8") as output:
        while not stop.is_set():
            try:
                record = {"time_unix": time.time()}
                for line in (proc / "status").read_text().splitlines():
                    key, _, value = line.partition(":")
                    if key in keys:
                        record[key] = value.strip()
                with (proc / "maps").open("rb") as maps:
                    record["map_count"] = sum(1 for _ in maps)
                output.write(json.dumps(record) + "\n")
                output.flush()
            except OSError:
                return
            stop.wait(5)


def run(name, command, cwd, env, receipts, source=None):
    record = {"cwd": str(cwd), "command": command, "started_unix": time.time()}
    if source:
        record["source_sha256"] = hashlib.sha256(source.read_bytes()).hexdigest()
    print(f"cd {shlex.quote(str(cwd))} && {shlex.join(command)}", flush=True)
    metadata = receipts / f"{name}.json"
    write_json(metadata, record)
    start = time.monotonic()
    log = receipts / f"{name}.log"
    with log.open("wb") as stream, subprocess.Popen(
        command, cwd=cwd, env=env, stdout=stream, stderr=subprocess.STDOUT
    ) as process:
        stop = threading.Event()
        sampler = None
        if name in ("BD01Subtree0", "BD01ReplayPartitioned", "BD01FrozenExact"):
            sampler = threading.Thread(target=sample_process,
                                       args=(process.pid, stop, receipts / f"{name}.samples.jsonl"))
            sampler.start()
        try:
            _, status, usage = os.wait4(process.pid, 0)
            process.returncode = os.waitstatus_to_exitcode(status)
        finally:
            stop.set()
            if sampler:
                sampler.join()
    code = process.returncode
    number = -code if code < 0 else None
    record.update(returncode=code, signal_number=number,
                  signal_name=signal.Signals(number).name if number else None,
                  core_dump_bit=os.WCOREDUMP(status) if number else False,
                  shell_exit=128 + number if number else code, wait_status=status,
                  elapsed_seconds=time.monotonic()-start, max_rss_kib=usage.ru_maxrss,
                  user_seconds=usage.ru_utime, system_seconds=usage.ru_stime,
                  major_page_faults=usage.ru_majflt)
    write_json(metadata, record)
    print(f"{name} rc={code} signal={record['signal_name']} "
          f"elapsed={record['elapsed_seconds']:.2f}s max_rss={usage.ru_maxrss} KiB", flush=True)
    if code:
        write_json(receipts / "resources-on-failure.json", system_snapshot())
        with log.open("rb") as stream:
            stream.seek(max(0, log.stat().st_size - 8192))
            sys.stdout.buffer.write(stream.read())
        raise SystemExit(record["shell_exit"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt_dir", type=Path)
    parser.add_argument("--reuse-root-joins", type=Path, help="verified previous close diagnostics")
    args = parser.parse_args()
    if platform.system() != "Linux":
        parser.error("the diagnostic requires Linux wait4 and /proc")
    receipts = args.receipt_dir.resolve()
    receipts.mkdir(parents=True, exist_ok=True)
    if any(receipts.glob("BD01Subtree0.json")):
        parser.error("use a new receipt directory for each replay")
    lean = shutil.which("lean")
    if not lean:
        parser.error("run inside the pinned lake env")
    inherited_paths = [str(Path(p).resolve()) for p in os.environ.get("LEAN_PATH", "").split(os.pathsep) if p]
    search = os.pathsep.join([str(WIDE), str(ROOT), *inherited_paths])
    env = dict(os.environ, LEAN_PATH=search)
    write_json(receipts / "environment.json", {
        "git_head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "run_id": os.environ.get("GITHUB_RUN_ID"), "run_attempt": os.environ.get("GITHUB_RUN_ATTEMPT"),
        "lean_path": search, "python": sys.version, "kernel": platform.release(),
    })
    write_json(receipts / "resources-before.json", system_snapshot())
    run("lean-version", [lean, "--version"], WIDE, env, receipts)

    def compile_module(name, directory, memory):
        source = directory / f"{name}.lean"
        flags = ["-M", str(memory)] if memory is not None else []
        command = [lean, "-j1", "-s65536", *flags, "-o", f"{name}.olean", source.name]
        run(name, command, directory, env, receipts, source)
        if not (directory / f"{name}.olean").is_file():
            raise RuntimeError(f"Lean exited successfully without the object for {name}")

    manifest = json.loads((WIDE / "build.json").read_bytes())
    deps = {name: children for name, children, _ in manifest["entries"]}
    parts = deps["BD01Subtree0"]
    for part in parts:
        for child in deps[part]:
            if not (WIDE / f"{child}.olean").is_file():
                raise FileNotFoundError(f"{part} requires the restored shard object {child}.olean")
    write_json(receipts / "root-parts.json", parts)
    if args.reuse_root_joins:
        restore_joins(args.reuse_root_joins, parts)
        prior_sha = (args.reuse_root_joins / "tested-sha.txt").read_text().strip()
        write_json(receipts / "reused-joins.json", {"tested_sha": prior_sha, "parts": parts})
        print(f"Restored {len(parts)} verified root joins from {prior_sha}", flush=True)
    else:
        for part in parts:
            compile_module(part, WIDE, 3800)
    for name, directory in (("BD01Subtree0", WIDE), ("BD01ReplayPartitioned", WIDE),
                            ("BD01FrozenExact", ROOT)):
        shutil.copyfile(directory / f"{name}.lean", receipts / f"{name}.lean")
        compile_module(name, directory, top_memory_mib() if directory == WIDE else None)
    run("axioms", [sys.executable, "-B", str(ROOT / "hosted-axioms.py"),
                   str(receipts / "BD01FrozenExact.log")], ROOT, env, receipts)
    write_json(receipts / "resources-after.json", system_snapshot())


if __name__ == "__main__":
    main()
