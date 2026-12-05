"""Build the generated subtree DAG on a hosted runner, recording each subprocess."""
import argparse
from collections import deque
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from graphlib import TopologicalSorter
from pathlib import Path
import shlex
import subprocess


def compile_one(name, generated, logs):
    cmd = ["timeout", "-k", "15s", "12m", "lean", "--threads=1", "-s", "65536",
           "-o", name + ".olean", name + ".lean"]
    log = logs / (name + ".log")
    print(f"begin {name} $ {shlex.join(cmd)}", flush=True)
    with log.open("wb") as output:
        output.write(f"$ {shlex.join(cmd)}\n".encode())
        output.flush()
        proc = subprocess.run(cmd, cwd=generated, stdout=output, stderr=subprocess.STDOUT)
        output.write(f"\nexit={proc.returncode}\n".encode())
    print(f"exit={proc.returncode} log={log.name}", flush=True)
    if proc.returncode or name == "FrozenNodeChunksBD02All":
        print(log.read_text(encoding="utf-8", errors="replace"), flush=True)
    proc.check_returncode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("generated", type=Path)
    parser.add_argument("logs", type=Path)
    args = parser.parse_args()
    generated = args.generated.resolve()
    logs = args.logs.resolve()
    logs.mkdir(parents=True, exist_ok=True)
    names = (generated / "layer-modules.txt").read_text(encoding="utf8").splitlines()
    if len(set(names)) != len(names) or names[-1] != "FrozenNodeChunksBD02All":
        raise ValueError("invalid subtree module manifest")
    modules = set(names)
    graph = TopologicalSorter()
    for name in names:
        with (generated / (name + ".lean")).open(encoding="utf8") as source:
            imports = [line.split()[1] for line in source if line.startswith("import ")]
        graph.add(name, *(dep for dep in imports if dep in modules))
    graph.prepare()
    ready = deque()
    active = {}
    workers = 2
    with ThreadPoolExecutor(max_workers=workers) as pool:
        while graph.is_active():
            ready.extend(graph.get_ready())
            while ready and len(active) < workers:
                name = ready.popleft()
                future = pool.submit(compile_one, name, generated, logs)
                active[future] = name
            finished, _ = wait(active, return_when=FIRST_COMPLETED)
            for future in finished:
                future.result()
                graph.done(active.pop(future))
    print(f"compiled_modules={len(modules)} final=FrozenNodeChunksBD02All", flush=True)


if __name__ == "__main__":
    main()
