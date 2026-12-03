"""Generate explicit Lean certificates for the BD-03 and BD-05 residual cases."""

import argparse
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from pathlib import Path


CASES = {3: (13, 4, 7), 5: (15, 5, 7)}


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def natural(value):
    return str(value) if value < 2 ** 32 else hex(value)


def lean_list(values):
    return "[" + ", ".join(map(str, values)) + "]"


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def data_table(values, *, contiguous):
    if len(values) == 1:
        return ".leaf " + natural(values[0])
    if contiguous:
        half = len(values) // 2
        left, right, constructor = values[:half], values[half:], ".branch"
    else:
        left, right, constructor = values[::2], values[1::2], ".node"
    return f"{constructor} ({data_table(left, contiguous=contiguous)})\n ({data_table(right, contiguous=contiguous)})"


def split_table(name, values, contiguous):
    definitions = []

    def visit(xs):
        if len(xs) <= 256:
            part = f"{name.lower()}Part{len(definitions):04}"
            kind = f"PackedBallTable {len(xs).bit_length() - 1}" if contiguous else "NatTable"
            definitions.append(f"def {part} : {kind} :=\n{data_table(xs, contiguous=contiguous)}\n")
            return part
        if contiguous:
            half = len(xs) // 2
            return f".branch ({visit(xs[:half])}) ({visit(xs[half:])})"
        return f".node ({visit(xs[::2])}) ({visit(xs[1::2])})"

    root = visit(values)
    return "\n".join(definitions), root


def build_model(verifier, n, t):
    output_count = 1 << (n - t)
    extreme = 1 | (1 << (output_count - 1))
    raw = verifier.deletion_balls(n, n - t)
    ordered = sorted(set(b for b in raw if not b & extreme), key=lambda b: (b.bit_count(), b))
    minimal, representatives = [], {}
    for mask in ordered:
        match = next((m for m in minimal if m & mask == m), mask)
        if match == mask:
            minimal.append(mask)
        representatives[mask] = match
    edges = verifier.compatible_neighbors(minimal, output_count)
    order = sorted(range(len(minimal)), key=lambda i: edges[i].bit_count(), reverse=True)[::-1]
    balls = [minimal[i] for i in order]
    neighbors = verifier.compatible_neighbors(balls, output_count)
    indices = {b: i for i, b in enumerate(balls)}
    ranks = [len(balls) if b & extreme else indices[representatives[b]] for b in raw]
    owners = [0] * output_count
    for i, b in enumerate(balls):
        for j in bits(b):
            owners[j] |= 1 << i
    return balls, owners, ranks, neighbors


def colour_data(group, pool, balls, owners):
    members = list(bits(group))
    available = (1 << len(owners)) - 1
    common = available
    for v in members:
        common &= balls[v]
    if common:
        j = max(bits(common), key=lambda o: (owners[o] & pool).bit_count())
        return f".output {j}", owners[j]
    anchor = min(members, key=lambda v: balls[v].bit_count())
    for a, b in combinations(bits(balls[anchor]), 2):
        union = owners[a] | owners[b]
        if group & ~union:
            continue
        both = owners[a] & owners[b]
        candidates = available
        for v in bits(group & ~both):
            candidates &= balls[v]
        if candidates:
            c = max(bits(candidates), key=lambda o: (owners[o] & pool).bit_count())
            return f".majority {a} {b} {c}", both | (union & owners[c])
    return f".explicit {lean_list(members)}", group


class Search:
    def __init__(self, balls, owners, rows):
        self.balls, self.owners, self.rows = balls, owners, rows
        self.nodes = 0

    def colour(self, group, remaining):
        return colour_data(group, remaining, self.balls, self.owners)

    def prefix(self, pool, count):
        remaining = pool
        colours = []
        for _ in range(count):
            if not remaining:
                break
            choices = remaining
            group = 0
            while choices:
                v = choices.bit_length() - 1
                bit = 1 << v
                group |= bit
                choices &= ~(bit | self.rows[v])
            colour, covered = self.colour(group, remaining)
            colours.append(colour)
            remaining &= ~covered
        return colours, remaining

    def child_pool(self, pool, todo, v):
        return (pool & ~(todo & ~((1 << v) - 1))) & self.rows[v]

    def solve(self, pool, need):
        self.nodes += 1
        if need == 0:
            raise ValueError("The search found an excluded clique")
        colours, todo = self.prefix(pool, need - 1)
        children = [f"({v}, {self.solve(self.child_pool(pool, todo, v), need - 1)})"
                    for v in reversed(list(bits(todo)))]
        return f".node {lean_list(colours)} [{',\n'.join(children)}]"


OPTIONS = """set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536
"""


def module_header(imports, ns, expose=False):
    visibility = "@[expose] public section" if expose else "public section"
    return f"module\n\n{imports}\n\n{visibility}\nnamespace {ns}\n\n{OPTIONS}\n"


def join_checks(predicate, pieces):
    if len(pieces) == 1:
        return pieces[0][2]
    half = len(pieces) // 2
    left, right = pieces[:half], pieces[half:]
    start, mid, end = left[0][0], right[0][0], right[-1][1]
    return (f"(@BD01.combine {predicate} {mid - start} {end - mid} {start} "
            f"{join_checks(predicate, left)} {join_checks(predicate, right)})")


def generate_data(dest, label, ns, n, t, balls, owners, ranks):
    depth = (len(balls) - 1).bit_length()
    padded = balls + [0] * ((1 << depth) - len(balls))
    imports = ["public import BinaryDeletionFormalization.ResidualCertificate",
               "public import BinaryDeletionFormalization.BD01Data"]
    tables = {"Balls": (f"PackedBallTable {depth}", padded, True),
              "Owners": ("NatTable", owners, False),
              "Ranks": ("NatTable", ranks, False)}
    for name, (kind, values, contiguous) in tables.items():
        imp = imports[0] if contiguous else imports[1]
        blocks, root = split_table(name, values, contiguous)
        # Imports re-export the table designers and their constructors.
        write(dest / f"{label}Data{name}.lean", module_header(imp, ns, True) +
              f"{blocks}\ndef data{name} : {kind} :=\n{root}\n\nend {ns}\n")
        imports.append(f"public import BinaryDeletionFormalization.{label}Data{name}")
    body = f"""open Residual

def model : Model where
  depth := {depth}
  size := {len(balls)}
  balls := dataBalls
  rank := dataRanks.get
  owner := dataOwners.get

def routes : Nat → Bool := routeOK model {n} {t}
def owners : Nat → Bool := ownerOK model

end {ns}
"""
    write(dest / f"{label}Data.lean", module_header("\n".join(imports), ns, True) + body)


def generate_validity(dest, label, ns, n, t):
    paths = []
    totals = []
    for field, stop, small, batch in (("routes", 1 << n, 32, 256), ("owners", 1 << (n - t), 1, 4)):
        groups = []
        for start in range(0, stop, batch):
            tag = f"{field.capitalize()}{start:05}"
            paths.append(tag)
            proofs, pieces = [], []
            for offset in range(start, start + batch, small):
                name = f"piece{offset:05}"
                pieces.append((offset, offset + small, name))
                proofs.append(f"private theorem {name} : BD01.scan {field} {small} {offset} = true := by decide +kernel")
            groups.append((start, start + batch, f"check{tag}"))
            write(dest / f"{label}Proofs" / f"{tag}.lean",
                  module_header(f"public import BinaryDeletionFormalization.{label}Data", ns) +
                  "\n".join(proofs) + f"\n\ntheorem check{tag} : BD01.scan {field} {batch} {start} = true :=\n"
                  f"  {join_checks(field, pieces)}\n\nend {ns}\n")
        totals.append(f"private theorem all{field.capitalize()} : BD01.scan {field} {stop} 0 = true :=\n"
                      f"  {join_checks(field, groups)}\n")
    imports = [f"public import BinaryDeletionFormalization.{label}Data"]
    imports += [f"import BinaryDeletionFormalization.{label}Proofs.{tag}" for tag in paths]
    body = f"""
theorem modelValid : Residual.Valid {n} {t} model where
  routes i hi := BD01.scan_at allRoutes (Nat.zero_le i) (by simpa using hi)
  owners i hi := BD01.scan_at allOwners (Nat.zero_le i) (by simpa using hi)

end {ns}
"""
    write(dest / f"{label}Validity.lean", module_header("\n".join(imports), ns) + "\n".join(totals) + body)


def generate_search(dest, label, ns, n, t, target, balls, owners, rows):
    engine = Search(balls, owners, rows)
    retained, need = n - t, target - 1
    pool = (1 << len(balls)) - 1
    cols, todo = engine.prefix(pool, need - 1)
    vertices = list(bits(todo))
    root_text = f"""open Residual CliqueSearch
open BD01 (Colour)

def initial : Nat := active model
def pending : Nat := {natural(todo)}
def rootColours : List Colour := {lean_list(cols)}

end {ns}
"""
    write(dest / f"{label}Root.lean",
          module_header(f"public import BinaryDeletionFormalization.{label}Data", ns, True) + root_text)
    imports = [f"public import BinaryDeletionFormalization.{label}Root"]
    leaves = []
    for start in range(0, len(vertices), 8):
        group = vertices[start:start + 8]
        tag = f"Search{start:05}"
        imports.append(f"import BinaryDeletionFormalization.{label}Proofs.{tag}")
        definitions = []
        links = []
        checks = f"checksNil model {retained} {need - 1} initial pending"
        for v in group:
            p = engine.child_pool(pool, todo, v)
            tree = engine.solve(p, need - 1)
            definitions.append(f"private def tree{v} : NoCliqueTree :=\n  {tree}\n\n"
                               f"private theorem check{v} : checkTree model {retained} {need - 1} {natural(p)} tree{v} = true :=\n"
                               "  by decide +kernel\n")
            links.append(f"  have branch{v} : Bound model {need - 1} (branchPool (neighbours model {retained}) initial pending {v}) := by\n"
                         f"    rw [show branchPool (neighbours model {retained}) initial pending {v} = {natural(p)} by decide +kernel]\n"
                         f"    exact checkTree_sound hm _ _ _ check{v}\n")
        for v in reversed(group):
            checks = f"checksCons branch{v} ({checks})"
        text = ("open Residual CliqueSearch\nopen BD01 (NoCliqueTree)\n\n" + "\n".join(definitions) +
                f"\ndef vertices{start:05} : List Nat := {lean_list(group)}\n\n"
                f"theorem group{start:05} (hm : Valid {n} {t} model) :\n"
                f"    Checks model {retained} {need - 1} initial pending vertices{start:05} := by\n"
                + "".join(links) + f"  exact {checks}\n\nend {ns}\n")
        write(dest / f"{label}Proofs" / f"{tag}.lean",
              module_header(f"public import BinaryDeletionFormalization.{label}Root", ns, True) + text)
        leaves.append(f"(⟨vertices{start:05}, group{start:05} hm⟩ : Group)")

    def combine(groups):
        if len(groups) == 1:
            return groups[0]
        mid = len(groups) // 2
        return f"(append {combine(groups[:mid])} {combine(groups[mid:])})"

    summary = f"""open Residual CliqueSearch
open BD01 (verticesMask)

private def Group := {{vs : List Nat // Checks model {retained} {need - 1} initial pending vs}}
private def append (x y : Group) : Group := ⟨x.val ++ y.val, checksAppend x.property y.property⟩
private def checked (hm : Valid {n} {t} model) : Group :=
  {combine(leaves)}
private def rootVertices : List Nat := {lean_list(vertices)}

theorem packingBound (hm : Valid {n} {t} model) : Bound model {need} initial := by
  apply boundFromChildren hm (classes := rootColours) (vs := rootVertices) (todo := pending)
  · decide +kernel
  · decide +kernel
  · decide +kernel
  · decide +kernel
  · exact (checked hm).property

end {ns}
"""
    write(dest / f"{label}Search.lean", module_header("\n".join(imports), ns) + summary)
    print(f"Generated {engine.nodes:,} search nodes in {len(leaves)} groups for {len(vertices):,} root branches", flush=True)


def generate_exact(dest, label, ns, n, t, target):
    imports = f"""public import BinaryDeletionFormalization.Constructions
public import BinaryDeletionFormalization.Maximum
public import BinaryDeletionFormalization.WitnessMasks
public import BinaryDeletionFormalization.{label}Validity
public import BinaryDeletionFormalization.{label}Search"""
    body = f"""theorem noClique : NoBallClique {n} {t} {target - 1} := by
  apply Residual.noBallClique modelValid (by decide +kernel) (by decide +kernel)
  intro C hC hp
  exact packingBound modelValid C hC hC hp

theorem lowerBound : ∃ C : Finset (Word {n}), IsDeletionCode {n} {t} C ∧ C.card = {target} := by
  have h : IsDeletionCodeList {n} {t} code{n}_{t}Words := by
    have hs : code{n}_{t}Words.Pairwise (fun u v => fastWordMask {t} u &&& fastWordMask {t} v = 0) := by
      decide +kernel
    exact hs.imp (fun he => disjoint_of_fast_masks he)
  have hn : code{n}_{t}Words.Nodup := by decide +kernel
  refine ⟨code{n}_{t}, isDeletionCode_of_listPairwise h, ?_⟩
  change code{n}_{t}Words.toFinset.card = {target}
  rw [List.toFinset_card_of_nodup hn]
  decide +kernel

theorem exactOptimum : IsExactOptimum {n} {t} {target} := by
  refine ⟨lowerBound, ?_⟩
  intro C hC
  exact Nat.le_of_lt_succ (code_card_le_of_noBallClique hC noClique)

theorem maxCodeSize_{n}_{t} : maxCodeSize {n} {t} = {target} := maxCodeSize_eq_of_exact exactOptimum

end {ns}
"""
    write(dest / f"{label}Exact.lean", module_header(imports, ns) + body)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=int, choices=CASES)
    parser.add_argument("--repository", type=Path, required=True)
    args = parser.parse_args()
    source = args.repository / "03-VERIFIER/original/DC/source/submitted_verify_deletion_optima.py"
    spec = spec_from_file_location("submitted_verifier", source)
    verifier = module_from_spec(spec)
    spec.loader.exec_module(verifier)
    n, t, target = CASES[args.case]
    label = f"BD{args.case:02}"
    ns = f"BinaryDeletion.{label}"
    dest = args.repository / "05-LEAN/source/Lean-Formalization/BinaryDeletionFormalization"
    balls, owners, ranks, rows = build_model(verifier, n, t)
    print(f"{label}: {len(balls):,} representative masks, {len(ranks):,} words, {len(owners)} outputs", flush=True)
    generate_data(dest, label, ns, n, t, balls, owners, ranks)
    generate_validity(dest, label, ns, n, t)
    if args.case == 5:
        from generate_bd05_cover import generate_covered_search

        generate_covered_search(dest, balls, owners, rows)
    else:
        generate_search(dest, label, ns, n, t, target, balls, owners, rows)
    generate_exact(dest, label, ns, n, t, target)
