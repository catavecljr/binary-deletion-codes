"""Kernel-check each BD-04 degree and combine contiguous intervals with Span."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import time

from generate_coverage import ROOT, combine, emit

SIZE = 9438
STRIDE = (SIZE + 7) // 8
BLOCK = 32
PREDICATE = "FrozenBD04DegreePredicate"
PREFIX = "FrozenBD04Degree"
FINAL = "FrozenBD04Degrees"
STAGES = ("calibrate", "shard", "assemble", "full", "sample")
SUFFIXES = (".lean", ".olean", ".olean.private", ".olean.server", ".ir")


def runs_of(bits, width):
    """Lengths from the low end, including an initial empty zero run when needed."""
    if not 0 <= bits < (1 << width):
        raise ValueError("out-of-range adjacency bits")
    pos, runs = 0, []
    while bits:
        zero = (bits & -bits).bit_length() - 1
        bits >>= zero
        one = ((bits + 1) & -(bits + 1)).bit_length() - 1
        runs.extend((zero, one))
        bits >>= one
        pos += zero + one
    if pos < width:
        runs.append(width-pos)
    return runs


def block_ids(shard, shards):
    # Logical block 0 belongs to calibration. Split the rest into adjacent ranges.
    remaining = (SIZE - 1) // BLOCK
    return range(1 + remaining * shard // shards, 1 + remaining * (shard + 1) // shards)


def block_name(start):
    return f"{PREFIX}Block{start:05d}"


def block_span(start):
    return (start, min(BLOCK, SIZE-start), f"degreeBlock{start:05d}")


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


class Replay:
    def __init__(self, folder, bundle, shards, emit_only):
        self.folder, self.bundle, self.shards = folder, bundle, shards
        self.emit_only = emit_only
        self.env = os.environ.copy()
        self.env["LEAN_PATH"] = os.pathsep.join((str(folder), self.env.get("LEAN_PATH", "")))
        self.graph = folder / "FrozenBD04OrderedRows.bin"
        if self.graph.stat().st_size != SIZE * STRIDE:
            raise ValueError("incomplete ordered graph input")
        self.identity = {}
        if not emit_only:
            head = subprocess.check_output(["git","rev-parse","HEAD"], cwd=ROOT, text=True).strip()
            if os.environ.get("GITHUB_SHA", head) != head:
                raise ValueError("checked-out source differs from GITHUB_SHA")
            self.identity = {"head": head, "shards": shards, "size": SIZE,
                             "graph_source": digest(folder/"FrozenBD04GraphInputs.lean"),
                             "graph_object": digest(folder/"FrozenBD04GraphInputs.olean"),
                             "row_bytes": digest(self.graph),
                             "toolchain": (ROOT/"05-LEAN/source/Lean-Formalization/lean-toolchain").read_text().strip()}

    def compile(self, name, audit=None):
        if self.emit_only:
            return
        # The combined theorem imports all degree blocks at once.
        memory_limit = "8192" if name == FINAL else "3500"
        cmd = ["timeout", "-k", "10s", "5m", "/usr/bin/time", "-f", "elapsed_s=%e max_rss_kb=%M",
               "lean", "--threads=1", "-M", memory_limit, "-s", "32768", "-o", name+".olean", name+".lean"]
        print("$", shlex.join(cmd), flush=True)
        start = time.monotonic()
        if audit:
            checked = subprocess.run(cmd, cwd=self.folder, env=self.env, stdout=subprocess.PIPE,
                                     stderr=subprocess.STDOUT)
            log = checked.stdout
            print(log.decode(), end="", flush=True)
            (self.folder/(name+".audit.log")).write_bytes(log)
        else:
            checked = subprocess.run(cmd, cwd=self.folder, env=self.env)
        print(f"module={name} exit={checked.returncode} elapsed_s={time.monotonic()-start:.3f}", flush=True)
        checked.check_returncode()
        if audit:
            expected = f"'BinaryDeletion.Frozen.BD04.{audit}' depends on axioms: ["
            rows = [line for line in log.decode().splitlines() if line.startswith(expected)]
            if len(rows) != 1 or not rows[0].endswith("]"):
                raise ValueError("missing axiom report for "+audit)
            if set(rows[0][len(expected):-1].split(", ")) - {"propext","Classical.choice","Quot.sound"}:
                raise ValueError("unapproved axiom report: "+rows[0])

    def predicate(self):
        emit(self.folder, PREDICATE, ["FrozenBD04GraphInputs", "BinaryDeletionFormalization.FrozenCoverage",
             "BinaryDeletionFormalization.FrozenDegree"], f"""def degreePredicate (i : Nat) : Bool :=
  FrozenGraphCertificate.checkDegree rowAtRank degreeAtRank {SIZE} i

theorem degree_singleton (i : Nat) (runs : List Nat)
    (ok : FrozenDegree.accepts {SIZE} (rowAtRank i) (degreeAtRank i) runs = true) :
    Span degreePredicate i 1 := by
  intro j lo hi
  have eq : j = i := by omega
  subst j
  exact FrozenDegree.degree_of_runs (n := {SIZE}) (row := rowAtRank) (degree := degreeAtRank) ok""")
        self.compile(PREDICATE)

    def join(self, name, span, parts, audit=False):
        imports = [mod for mod, _ in parts]
        joins, root = combine("degree", [leaf for _,leaf in parts])
        first, length, theorem = span
        joins.append(f"theorem {theorem} : Span degreePredicate {first} {length} := {root}")
        if audit:
            joins += [f"#check {theorem}", f"#print axioms {theorem}"]
        emit(self.folder, name, imports, "\n\n".join(joins))
        self.compile(name, theorem if audit else None)

    def piece(self, start, witnesses, saved):
        # Each kernel reduction only addresses one row and its literal witness.
        count = len(witnesses)
        name = f"{PREFIX}Rows{start:05d}x{count}"
        span = start, count, f"degreePiece{start:05d}x{count}"
        body, leaves = [], []
        for i,runs in enumerate(witnesses, start):
            ident = f"degreeRow{i:05d}"
            body += [f"private def runs{i} : List Nat := {runs}",
                     f"private theorem {ident} : Span degreePredicate {i} 1 :=",
                     f"  degree_singleton {i} runs{i} (by decide +kernel)"]
            leaves.append((i,1,ident))
        joins, root = combine("degree", leaves)
        body += joins + [f"theorem {span[2]} : Span degreePredicate {start} {count} := {root}"]
        emit(self.folder,name,[PREDICATE],"\n\n".join(body))
        try:
            self.compile(name)
        except subprocess.CalledProcessError as e:
            if count == 1 or e.returncode not in (124,134,137):
                raise
            # Reuse the original group name for a cheap join of individually proven rows.
            print(f"isolating {count} rows after {name} exit={e.returncode}", flush=True)
            parts = [self.piece(i, [w], saved) for i,w in enumerate(witnesses,start)]
            self.join(name,span,parts)
        saved.append(name)
        return name,span

    def block(self, rows, first, saved):
        start, count, theorem = block_span(first)
        rows.seek(STRIDE*start)
        witnesses = [runs_of(int.from_bytes(rows.read(STRIDE), "little"), SIZE) for _ in range(count)]
        parts = []
        offset = 0
        while offset < count:
            stop = offset + 1
            terms = len(witnesses[offset])
            # Dense witnesses and every row of the failed first block get a fresh process.
            while (start != 0 and stop < count and stop-offset < 4
                   and terms + len(witnesses[stop]) <= 240):
                terms += len(witnesses[stop])
                stop += 1
            parts.append(self.piece(start+offset,witnesses[offset:stop],saved))
            offset = stop
        name = block_name(start)
        self.join(name,(start,count,theorem),parts,audit=(start==0))
        saved.append(name)

    def save(self, label, starts, modules):
        if self.emit_only:
            return
        dest = self.bundle/label
        dest.mkdir(parents=True, exist_ok=True)
        files = {}
        for mod in modules:
            for ext in SUFFIXES:
                src = self.folder/(mod+ext)
                if not src.is_file() and ext not in (".lean",".olean"):
                    continue
                shutil.copyfile(src,dest/src.name)
                files[src.name] = digest(src)
        info = {"inputs": self.identity, "blocks": list(starts), "files": files}
        (dest/"manifest.json").write_text(json.dumps(info,sort_keys=True)+"\n",encoding="utf8")
        print(f"saved={label} blocks={len(starts)} modules={len(modules)} files={len(files)}",flush=True)

    def restore(self, label, starts, predicate_only=False):
        if self.emit_only:
            return
        source = self.bundle/label
        info = json.loads((source/"manifest.json").read_text())
        if info["inputs"] != self.identity or info["blocks"] != list(starts):
            raise ValueError(f"wrong candidate, graph or interval for {label}")
        files = info["files"]
        expected = [block_name(BLOCK*i) for i in starts]
        if label == "calibration":
            expected.append(PREDICATE)
        if any(m+ext not in files for m in expected for ext in (".lean",".olean")):
            raise ValueError("missing required proof object in "+label)
        for file,sha in files.items():
            if Path(file).name != file or not file.startswith(PREFIX) or not file.endswith(SUFFIXES):
                raise ValueError("unexpected package member "+file)
            if predicate_only and file not in {PREDICATE+ext for ext in SUFFIXES}:
                continue
            src, dest = source/file,self.folder/file
            if digest(src) != sha or (dest.exists() and digest(dest) != sha):
                raise ValueError("proof object differs: "+file)
            if not dest.exists():
                shutil.copyfile(src,dest)
        print(f"verified={label} blocks={len(starts)} predicate_only={predicate_only}",flush=True)

    def part(self, shard):
        calibration = shard is None
        blocks = [0] if calibration else block_ids(shard,self.shards)
        label = "calibration" if calibration else f"shard-{shard:02d}"
        saved = []
        if calibration:
            self.predicate()
            saved.append(PREDICATE)
        else:
            self.restore("calibration",[0],predicate_only=True)
        with self.graph.open("rb") as rows:
            for i in blocks:
                self.block(rows,i*BLOCK,saved)
        self.save(label,blocks,saved)

    def assemble(self):
        ids = [0]
        self.restore("calibration",ids)
        for shard in range(self.shards):
            blocks = block_ids(shard,self.shards)
            self.restore(f"shard-{shard:02d}",blocks)
            ids.extend(blocks)
        starts = [i*BLOCK for i in ids]
        if starts != list(range(0,SIZE,BLOCK)):
            raise ValueError("degree shard coverage differs from the full interval")
        joins,root = combine("degree",[block_span(i) for i in starts])
        joins += [f"""theorem frozenDegrees (i : Nat) (hi : i < {SIZE}) :
    FrozenGraphCertificate.checkDegree rowAtRank degreeAtRank {SIZE} i = true :=
  {root} i (Nat.zero_le _) hi

#check frozenDegrees
#print axioms frozenDegrees"""]
        emit(self.folder,FINAL,[block_name(i) for i in starts],"\n\n".join(joins))
        self.compile(FINAL,"frozenDegrees")
        print(f"assembled {len(starts)} blocks covering [0,{SIZE})",flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory",type=Path)
    p.add_argument("--mode",choices=STAGES,required=True)
    p.add_argument("--shards",type=int,default=8)
    p.add_argument("--shard",type=int)
    p.add_argument("--bundle",type=Path)
    p.add_argument("--emit-only",action="store_true")
    args = p.parse_args()
    if not (1 <= args.shards <= (SIZE-1)//BLOCK):
        p.error("invalid shard count")
    if (args.mode=="shard") != (args.shard is not None) or (args.shard is not None and not 0<=args.shard<args.shards):
        p.error("shard mode needs one zero-based index below --shards")
    folder = args.directory.resolve()
    bundle = (args.bundle or folder/"degree-parts").resolve()
    if any(path==ROOT or ROOT in path.parents for path in (folder,bundle)):
        p.error("use directories outside the checkout")
    replay = Replay(folder,bundle,args.shards,args.emit_only)
    if args.mode == "sample":
        replay.predicate()
        with replay.graph.open("rb") as rows:
            for idx in (0,SIZE//2,SIZE-1):
                rows.seek(idx*STRIDE)
                replay.piece(idx,[runs_of(int.from_bytes(rows.read(STRIDE),"little"), SIZE)],[])
    if args.mode in ("calibrate","full"):
        replay.part(None)
    if args.mode == "shard":
        replay.part(args.shard)
    if args.mode == "full":
        for shard in range(args.shards):
            replay.part(shard)
    if args.mode in ("assemble","full"):
        replay.assemble()


if __name__ == "__main__":
    main()
