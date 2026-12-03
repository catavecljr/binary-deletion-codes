"""Generate smaller kernel obligations for the existing BD-05 search."""

from dataclasses import dataclass

from generate_residual import Search, bits, lean_list, module_header, natural, write


NAMESPACE = "BinaryDeletion.BD05"
PREFIX = "BinaryDeletionFormalization"


@dataclass(frozen=True)
class WitnessedColour:
    mask: int
    witnesses: list[tuple[int, list[int]]]


class CoveredSearch(Search):
    def colour(self, group, remaining):
        colour, covered = super().colour(group, remaining)
        if not colour.startswith(".explicit ") or group.bit_count() <= 32:
            return f".ordinary ({colour})", covered

        witnesses = []
        for vertex in bits(group):
            allowed = list(bits(self.balls[vertex]))
            pending = group
            outputs = []
            while pending:
                best = max(allowed, key=lambda o: (self.owners[o] & pending).bit_count())
                new_pending = pending & ~self.owners[best]
                if new_pending == pending:
                    raise ValueError(f"Output witnesses fail to cover the class of vertex {vertex}")
                outputs.append(best)
                pending = new_pending
            witnesses.append((vertex, outputs))
        return WitnessedColour(group, witnesses), covered


def colour_declarations(name, colour, *, public=False):
    visibility = "" if public else "private "
    if isinstance(colour, str):
        return (f"{visibility}def {name} : CoverColour := {colour}\n"
                f"{visibility}theorem {name}OK : {name}.check model 10 = true := by decide +kernel\n")

    blocks = [f"{visibility}def {name}Mask : Nat := {natural(colour.mask)}"]
    parts = []
    for start in range(0, len(colour.witnesses), 96):
        part = f"{name}Part{start:05}"
        parts.append(part)
        data = [f"({v}, {lean_list(os)})" for v, os in colour.witnesses[start:start + 96]]
        blocks.append(f"{visibility}def {part} : List (Nat × List Nat) := {lean_list(data)}\n"
                      f"{visibility}theorem {part}OK : {part}.all (coverRow model 10 {name}Mask) = true := by\n"
                      "  decide +kernel")
    proof_parts = ", ".join(f"{part}OK" for part in parts)
    blocks.append(f"{visibility}def {name}Parts : List (List (Nat × List Nat)) := {lean_list(parts)}\n"
                  f"{visibility}noncomputable def {name} : CoverColour :=\n"
                  f"  .witnessed {name}Mask {name}Parts.flatten\n\n"
                  f"{visibility}theorem {name}OK : {name}.check model 10 = true := by\n"
                  f"  unfold {name}\n"
                  "  apply CoverColour.check_witnessed_flatten\n"
                  "  · decide +kernel\n"
                  "  · decide +kernel\n"
                  f"  · simp only [{name}Parts, List.all_cons, List.all_nil, {proof_parts}, Bool.and_self]")
    return "\n\n".join(blocks) + "\n"


def proof_checks(need, pool, todo, entries):
    links = []
    checks = f"checksNil model 10 {need - 1} {pool} {todo}"
    for vertex, child_pool, theorem in entries:
        branch = f"branchPool (neighbours model 10) {pool} {todo} {vertex}"
        links.append(f"  have branch{vertex} : Bound model {need - 1} ({branch}) := by\n"
                     f"    rw [show {branch} = {natural(child_pool)} by decide +kernel]\n"
                     f"    exact {theorem} hm\n")
    for vertex, _, _ in reversed(entries):
        checks = f"checksCons branch{vertex} ({checks})"
    return "".join(links), checks


def colours_proof(names):
    return ", ".join(["List.all_cons", "List.all_nil", *[c + "OK" for c in names], "Bool.and_self"])


def covered_subtree(engine, pool, need, name, declarations):
    engine.nodes += 1
    if need == 0:
        raise ValueError("The search found an excluded clique")
    colours, todo = engine.prefix(pool, need - 1)
    vertices = list(bits(todo))
    children = []
    for vertex in vertices:
        child_pool = engine.child_pool(pool, todo, vertex)
        child_name = f"{name}V{vertex}"
        covered_subtree(engine, child_pool, need - 1, child_name, declarations)
        children.append((vertex, child_pool, child_name))
    names = [f"{name}Colour{i}" for i in range(len(colours))]
    declarations.extend(colour_declarations(c, data) for c, data in zip(names, colours, strict=True))
    links, checks = proof_checks(need, natural(pool), natural(todo), children)
    valid = (f"  · change ({lean_list(names)} : List CoverColour).all (CoverColour.check model 10) = true\n"
             f"    simp only [{colours_proof(names)}]\n" if names else "  · rfl\n")
    declarations.append(f"private theorem {name} (hm : Valid 15 5 model) : Bound model {need} {natural(pool)} := by\n"
                        + links +
                        f"  apply boundFromCoveredChildren hm (classes := {lean_list(names)})\n"
                        f"    (vs := {lean_list(vertices)}) (todo := {natural(todo)})\n"
                        "  · decide +kernel\n"
                        + valid +
                        "  · decide +kernel\n"
                        "  · decide +kernel\n"
                        f"  · exact {checks}\n")


def assemble(groups):
    if len(groups) == 1:
        return groups[0]
    mid = len(groups) // 2
    return f"(append {assemble(groups[:mid])} {assemble(groups[mid:])})"


def generate_covered_search(dest, balls, owners, rows):
    engine = CoveredSearch(balls, owners, rows)
    pool = (1 << len(balls)) - 1
    colours, todo = engine.prefix(pool, 5)
    vertices = list(bits(todo))
    ns = NAMESPACE
    header = module_header(f"public import {PREFIX}.BD05Data\npublic import {PREFIX}.ResidualColourCover", ns, True)
    write(dest / "BD05Root.lean", header + f"""open Residual

def initial : Nat := active model
def pending : Nat := {natural(todo)}

end {ns}
""")
    root_import = f"public import {PREFIX}.BD05Root"
    imports = [root_import]
    header = module_header(root_import, ns, True)
    roots = []
    for i, colour in enumerate(colours):
        module, name = f"BD05RootColour{i}", f"rootColour{i}"
        roots.append(name)
        imports.append(f"import {PREFIX}.{module}")
        write(dest / f"{module}.lean", header + "open Residual\n\n"
              + colour_declarations(name, colour, public=True) + f"\nend {ns}\n")

    leaves = []
    for start in range(0, len(vertices), 8):
        group = vertices[start:start + 8]
        tag = f"{start:05}"
        imports.append(f"import {PREFIX}.BD05Proofs.Search{tag}")
        leaves.append(f"(⟨vertices{tag}, group{tag} hm⟩ : Group)")
        declarations = []
        children = []
        for vertex in group:
            p = engine.child_pool(pool, todo, vertex)
            name = f"vertex{vertex}"
            covered_subtree(engine, p, 5, name, declarations)
            children.append((vertex, p, name))
        links, checks = proof_checks(6, "initial", "pending", children)
        text = (header + "open Residual CliqueSearch\n\n" + "\n".join(declarations) +
                f"\ndef vertices{tag} : List Nat := {lean_list(group)}\n\n"
                f"theorem group{tag} (hm : Valid 15 5 model) : Checks model 10 5 initial pending vertices{tag} := by\n"
                + links + f"  exact {checks}\n\nend {ns}\n")
        write(dest / "BD05Proofs" / f"Search{tag}.lean", text)

    summary = f"""open Residual

private def Group := {{vs : List Nat // Checks model 10 5 initial pending vs}}
private def append (x y : Group) : Group := ⟨x.val ++ y.val, checksAppend x.property y.property⟩
private def checked (hm : Valid 15 5 model) : Group :=
  {assemble(leaves)}
private noncomputable def rootColours : List CoverColour := {lean_list(roots)}
private def rootVertices : List Nat := {lean_list(vertices)}

theorem packingBound (hm : Valid 15 5 model) : Bound model 6 initial := by
  apply boundFromCoveredChildren hm (classes := rootColours) (vs := rootVertices) (todo := pending)
  · decide +kernel
  · change rootColours.all (CoverColour.check model 10) = true
    simp only [rootColours, {colours_proof(roots)}]
  · decide +kernel
  · decide +kernel
  · exact (checked hm).property

end {ns}
"""
    write(dest / "BD05Search.lean", module_header("\n".join(imports), ns) + summary)
    print(f"Generated {engine.nodes:,} search nodes in {len(leaves)} groups for {len(vertices):,} root branches", flush=True)
