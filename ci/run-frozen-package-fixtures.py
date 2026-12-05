"""Build just the ranked rows and run the real-tree mutations in a fresh Lean process."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import shlex
import subprocess
import sys


def main():
    case, package_arg, fixtures_arg = sys.argv[1:]
    instance = {"BD03": "13_4", "BD05": "15_5"}[case]
    package = Path(package_arg).resolve()
    fixtures = Path(fixtures_arg).resolve()
    src = package / "proof"
    modules = (src / f"{case}-literals.txt").read_text().splitlines()
    if modules[-1] != f"{case}Ranked":
        raise SystemExit(f"{case}: ranked module must follow its row literals")
    lake_path = [str(Path(p).resolve()) for p in os.environ["LEAN_PATH"].split(os.pathsep) if p]
    with TemporaryDirectory(prefix="frozen-fixtures-") as tmp:
        env = dict(os.environ, LEAN_PATH=os.pathsep.join([tmp, *lake_path]))

        def lean(cwd, args):
            cmd = ["lean", "-j1", "-s65536", *args]
            print(shlex.join(cmd), flush=True)
            result = subprocess.run(cmd, cwd=cwd, env=env)
            print(f"exit {result.returncode}  {shlex.join(cmd)}", flush=True)
            result.check_returncode()

        def compile_row(module):
            lean(src, ["-o", str(Path(tmp) / (module + ".olean")), module + ".lean"])

        compile_row("FrozenFast")
        lean(fixtures, ["-o", str(Path(tmp) / "PackageTreeFixtures.olean"), "PackageTreeFixtures.lean"])
        with ThreadPoolExecutor(max_workers=2) as pool:
            list(pool.map(compile_row, modules[:-1]))
        compile_row(modules[-1])
        tree = package / "inputs" / f"no_clique_tree_{instance}.bin"
        lean(fixtures, ["--run", f"{case}TreeFixtures.lean", str(tree)])


if __name__ == "__main__":
    main()
