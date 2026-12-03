
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import argparse
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
DC = ROOT / "03-VERIFIER/original/DC"
XUAN = ROOT / "06-ARCHIVE/xuan/outputs/open-problem-notes"
CASES = [(12, 3), (12, 4), (13, 4), (14, 5), (15, 5)]

def run_job(logs, label, cwd, script, args, timeout=1800):
    cmd = [sys.executable, "-B", script, *args]
    if script == "verifier/check_search_certificate.py":
        # Import the historical entry point without its result JSON write.
        code = ("import sys; sys.path.insert(0, 'verifier'); "
                "import check_search_certificate as checker; "
                "checker.verify_case(int(sys.argv[1]), int(sys.argv[2]))")
        cmd = [sys.executable, "-B", "-c", code, *args[1:]]
    start = datetime.now().astimezone()
    started = time.monotonic()
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1",
               PYTHONDONTWRITEBYTECODE="1", PYTHONOPTIMIZE="")
    exit_code = None
    status = "exited"
    with (logs / f"{label}.stdout.txt").open("wb") as stdout, (logs / f"{label}.stderr.txt").open("wb") as stderr:
        try:
            proc = subprocess.run(cmd, cwd=cwd, env=env, stdout=stdout, stderr=stderr, timeout=timeout)
            exit_code = proc.returncode
        except subprocess.TimeoutExpired:
            status = "timeout"
        except OSError as exc:
            status = "launch_error"
            stderr.write(str(exc).encode("utf-8"))
    record = {
        "command": cmd, "working_directory_relative_to_freeze": cwd.relative_to(ROOT).as_posix(),
        "started": start.isoformat(), "finished": datetime.now().astimezone().isoformat(),
        "elapsed_seconds": round(time.monotonic()-started, 3), "timeout_seconds": timeout,
        "state": status, "exit_code": exit_code, "python": sys.version,
        "os": platform.platform(), "stdout": f"{label}.stdout.txt", "stderr": f"{label}.stderr.txt",
    }
    (logs / f"{label}.json").write_text(json.dumps(record, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(f"{label}: {status} {exit_code} ({record['elapsed_seconds']} s)", flush=True)
    return status == 'exited' and exit_code == 0

def args(n, t):
    return ("--case", str(n), str(t))

def jobs(mode):
    if mode == "submitted":
        return [(f"submitted-{n}-{t}", DC / "source", "submitted_verify_deletion_optima.py", args(n, t))
                for n, t in CASES] + [("submitted-all", DC / "source", "submitted_verify_deletion_optima.py", ())]
    if mode == "named":
        return [(f"named-original-{n}-{t}", XUAN, "verify_deletion_optima.py", args(n, t))
                for n, t in CASES] + [("named-original-all", XUAN, "verify_deletion_optima.py", ())]
    if mode == "historical-checker":
        return [(f"tree-{n}-{t}", DC, "verifier/check_search_certificate.py", args(n, t))
                for n, t in CASES]
    if mode == "historical-independent":
        return [("historical-independent-all", DC, "verifier/verify_deletion_optima.py", ())]
    if mode == "independent":
        return [("independent-audit", ROOT, "03-VERIFIER/independent/audit.py", ())]
    raise ValueError(mode)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Replay verification into a new, external log directory.")
    parser.add_argument("mode", choices=["named", "submitted", "historical-checker",
                                         "historical-independent", "independent"])
    parser.add_argument("workers", type=int)
    parser.add_argument("log_directory", type=Path)
    args_parsed = parser.parse_args()
    output = args_parsed.log_directory.resolve()
    if output == ROOT or output.is_relative_to(ROOT):
        parser.error("log directory must be outside the frozen tree")
    output.mkdir(parents=True)
    with ThreadPoolExecutor(max_workers=args_parsed.workers) as pool:
        futures = [pool.submit(run_job, output, *job) for job in jobs(args_parsed.mode)]
        if not all([future.result() for future in futures]):
            raise SystemExit(1)
