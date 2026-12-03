
"""Generate kernel-checkable Lean certificates for the no-11-clique result."""
import argparse
from itertools import combinations
from pathlib import Path

from generate_tables import MODULES, input_tables, root_todo
from search_fragments import FIRST_IMPORTS, OPTIONS, write_search_group

GROUP_SIZE = 4
MAX_TREE_TEXT = 100_000


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def fixed_cover(rows, pool, length):
    for _ in range(length):
        extra = pool
        if not extra:
            return
        group = 0
        while extra:
            index = extra.bit_length() - 1
            bit = 1 << index
            group |= bit
            extra &= ~(bit | rows[index])
        yield group
        pool &= ~group


def lean_list(values):
    return "[" + ", ".join(map(str, values)) + "]"


class Builder:
    def __init__(self, tables):
        self.rows = tables["edgeTable"]
        self.balls = tables["ballTable"]
        self.owners = tables["ownerTable"]
        self.top = (1 << len(self.rows)) - 1
        self.todo = root_todo(self.rows)
        self.root_slots = list(indices(self.todo))
        self.serial = 0

    def describe(self, group, pool):
        all_outputs = (1 << 512) - 1
        members = list(indices(group))
        for v in members:
            all_outputs &= self.balls[v]
        if all_outputs:
            out = max(indices(all_outputs), key=lambda j: (self.owners[j] & pool).bit_count())
            return f".output {out}", self.owners[out]
        anchor = min(members, key=lambda i: self.balls[i].bit_count())
        for a, b in combinations(indices(self.balls[anchor]), 2):
            union = self.owners[a] | self.owners[b]
            if group & ~union:
                continue
            both = self.owners[a] & self.owners[b]
            common = (1 << 512) - 1
            for v in indices(group & ~both):
                common &= self.balls[v]
                if not common:
                    break
            if common:
                c = max(indices(common), key=lambda j: (self.owners[j] & pool).bit_count())
                return f".majority {a} {b} {c}", both | (self.owners[c] & union)
        return f".explicit {lean_list(members)}", group

    def branch_pool(self, pool, todo, v):
        removed = todo & ~((1 << v) - 1)
        return (pool & ~removed) & self.rows[v]

    def tree(self, pool, need, definitions):
        if not need:
            raise RuntimeError("Found the excluded clique")
        todo = pool
        cols = []
        for group in fixed_cover(self.rows, pool, need - 1):
            col, mask = self.describe(group, todo)
            cols.append(col)
            todo &= ~mask

        children = []
        for vertex in reversed(list(indices(todo))):
            child_pool = self.branch_pool(pool, todo, vertex)
            children.append((vertex, child_pool, self.tree(child_pool, need - 1, definitions)))

        expression = None
        if all(child[2][0] is not None for child in children):
            child_list = ",\n".join(f"({v}, {child[0]})" for v, _, child in children)
            maybe_expression = f".node {lean_list(cols)} [{child_list}]"
            if len(maybe_expression) <= MAX_TREE_TEXT:
                expression = maybe_expression
        if expression is not None:
            return expression, None

        name = self.fresh()
        links = []
        for vertex, child_pool, (data, proven) in children:
            if data is not None:
                proven = self.make_primitive(need - 1, child_pool, data, definitions)
            link = f"link{vertex}"
            links.append(
                f"  have {link} : Bound model {need - 1} "
                f"(branchPool model.row {pool} {todo} {vertex}) := by\n"
                f"    rw [show branchPool model.row {pool} {todo} {vertex} = {child_pool} "
                f"by decide +kernel]\n"
                f"    exact {proven} hm\n"
            )
        vertices = lean_list(v for v, _, _ in children)
        checks = f"checksNil model {need - 1} {pool} {todo}"
        for vertex, _, _ in reversed(children):
            checks = f"checksCons link{vertex} ({checks})"

        definitions.append(
            f"private def {name}Colours : List Colour := {lean_list(cols)}\n\n"
            f"private theorem {name} (hm : Valid model) : Bound model {need} {pool} := by\n"
            + "".join(links) +
            f"  refine boundFromChildren hm (classes := {name}Colours) (todo := {todo}) "
            f"(k := {need - 1}) (vs := {vertices}) ?_ ?_ ?_ ?_ ?_\n"
            f"  · decide +kernel\n  · decide +kernel\n  · decide +kernel\n  · decide +kernel\n"
            f"  · exact {checks}\n"
        )
        return None, name

    def fresh(self):
        self.serial += 1
        return f"proof{self.serial}"

    def make_primitive(self, need, pool, tree, definitions):
        name = self.fresh()
        definitions.append(
            f"private def {name}Data : NoCliqueTree :=\n  {tree}\n\n"
            f"private theorem {name}Check : checkTree model {need} {pool} "
            f"{name}Data = true := by decide +kernel\n\n"
            f"private theorem {name} (hm : Valid model) : Bound model {need} {pool} :=\n"
            f"  treeBound hm {name}Check\n"
        )
        return name

    def build_module(self, group, vertices):
        self.serial = 0
        defs = []
        top_proofs = []
        for v in vertices:
            pool = self.branch_pool(self.top, self.todo, v)
            term, bound = self.tree(pool, 10, defs)
            if term is not None:
                bound = self.make_primitive(10, pool, term, defs)
            top_proofs.append(
                f"  have linkRoot{v} : Bound model 10 "
                f"(branchPool model.row (allVertices model) rootTodo {v}) := by\n"
                f"    rw [show branchPool model.row (allVertices model) rootTodo {v} = {pool} by decide +kernel]\n"
                f"    exact {bound} hm\n"
            )

        checks = "checksNil model 10 (allVertices model) rootTodo"
        for v in reversed(vertices):
            checks = f"checksCons linkRoot{v} ({checks})"
        prefix = f"""{FIRST_IMPORTS}

namespace BinaryDeletion.BD01

open CliqueSearch
{OPTIONS}

"""
        return (prefix + "\n".join(defs) +
                f"\ndef vertices{group} : List Nat := {lean_list(vertices)}\n\n"
                f"theorem group{group} (hm : Valid model) :\n"
                f"    Checks model 10 (allVertices model) rootTodo vertices{group} := by\n"
                + "".join(top_proofs) + f"  exact {checks}\n\n"
                "end BinaryDeletion.BD01\n")


def summary(builder, groups):
    blocks = "module\n\n" + FIRST_IMPORTS + "\n" + "\n".join(
        f"import BinaryDeletionFormalization.SearchProofs.Block{g}" for g in groups
    )
    classes = []
    todo = builder.top
    for group in fixed_cover(builder.rows, builder.top, 10):
        col, _ = builder.describe(group, todo)
        classes.append(col)
        todo &= ~group
    assert todo == builder.todo
    payload = """
public section
namespace BinaryDeletion.BD01
open CliqueSearch
set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 8192

private def rootClasses : List Colour := COLOURS

private def CheckedGroup := {vs : List Nat // Checks model 10 (allVertices model) rootTodo vs}

private def combineGroups (x y : CheckedGroup) : CheckedGroup :=
  ⟨x.val ++ y.val, checksAppend x.property y.property⟩

private def groupedRoot (hm : Valid model) : CheckedGroup :=
  PROOF_TERM

private def closedVertices : List Nat := VERTICES

private theorem rootClassLength : rootClasses.length ≤ 10 := by decide +kernel
private theorem rootClassesValid : rootClasses.all (colourOK model) = true := by decide +kernel
private theorem rootClassCoverage :
    diff (diff (allVertices model) rootTodo) (coloursMask model rootClasses) = 0 := by decide +kernel
private theorem closedVerticesMask : verticesMask closedVertices = rootTodo := by decide +kernel

private theorem checkedRoot (hm : Valid model) :
    Checks model 10 (allVertices model) rootTodo closedVertices :=
  (groupedRoot hm).property

theorem rootBound (hm : Valid model) : Bound model 11 (allVertices model) :=
  boundFromChildren hm rootClassLength rootClassesValid rootClassCoverage closedVerticesMask (checkedRoot hm)

end BinaryDeletion.BD01
"""
    def group_term(ids):
        if len(ids)==1:
            g=ids[0]
            return f"(⟨vertices{g}, group{g} hm⟩ : CheckedGroup)"
        mid=len(ids)//2
        return f"(combineGroups {group_term(ids[:mid])} {group_term(ids[mid:])})"

    return blocks+payload.replace("COLOURS",lean_list(classes)).replace("PROOF_TERM",group_term(groups)).replace(
        "VERTICES",lean_list(builder.root_slots))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--block", type=int, help="Generate a single block for profiling")
    selection.add_argument("--shard", type=int, help="Generate one modulo partition of the blocks")
    selection.add_argument("--index", action="store_true", help="Generate just the index for assembly")
    parser.add_argument("--shards", type=int, default=1)
    parser.add_argument("--output",type=Path,default=MODULES)
    options=parser.parse_args()
    builder=Builder(input_tables())
    dest=options.output/"SearchProofs"
    dest.mkdir(parents=True,exist_ok=True)
    starts=range(0,len(builder.root_slots),GROUP_SIZE)
    if options.block is not None and not 0 <= options.block < len(starts):
        parser.error("Block is out of range")
    if options.shard is not None and not 0 <= options.shard < options.shards:
        parser.error("Shard must be in [0, shards)")
    groups=[]
    for b,start in enumerate(starts):
        label=f"{b:04d}"
        groups.append(label)
        if options.index:
            continue
        if options.block is not None and b!=options.block:
            continue
        if options.shard is not None and b % options.shards != options.shard:
            continue
        vs=builder.root_slots[start:start+GROUP_SIZE]
        source=builder.build_module(label,vs)
        final = dest / f"Block{label}.lean"
        fragments = write_search_group(final, source)
        if b%20==0 or options.block is not None:
            print(f"Block {label}: {len(source):,} source bytes in {fragments} modules",flush=True)
    if options.block is None and options.shard is None:
        (options.output/"BD01SearchChecked.lean").write_text(summary(builder,groups),encoding="utf-8",newline="\n")
        print(f"Indexed {len(groups)} blocks for {len(builder.root_slots)} root branches.",flush=True)


if __name__=="__main__":
    main()
