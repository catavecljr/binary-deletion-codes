"""Keep large generated Lean checks in small modules with opaque bounds."""

import re


MAX_FRAGMENT_TEXT = 3_000_000
FIRST_IMPORTS = """public import BinaryDeletionFormalization.BD01Compose
public import BinaryDeletionFormalization.BD01Data"""
OPTIONS = """set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 8192"""


def write_search_group(path, source):
    label = path.stem.removeprefix("Block")
    body = source.split(OPTIONS + "\n\n", 1)[1].rsplit("end BinaryDeletion.BD01", 1)[0]
    body = re.sub(r"(?m)^private theorem (proof[0-9]+) \(hm", r"theorem \1 (hm", body)
    body = re.sub(r"\bproof([0-9]+(?:Data|Check|Colours)?)\b", rf"b{label}_proof\1", body)
    starts = [match.start() for match in re.finditer(
        r"(?m)^private def b[0-9]+_proof[0-9]+(?:Data|Colours) :|^def vertices[0-9]+ :", body
    )]
    boundaries = sorted({0, len(body), *starts})
    fragments = []
    current = []
    length = 0
    for start, end in zip(boundaries, boundaries[1:]):
        unit = body[start:end]
        if not unit.strip():
            continue
        if current and length + len(unit) > MAX_FRAGMENT_TEXT:
            fragments.append("".join(current))
            current = []
            length = 0
        current.append(unit)
        length += len(unit)
    fragments.append("".join(current))

    imports = FIRST_IMPORTS
    for i, fragment in enumerate(fragments):
        name = path.stem if i == len(fragments) - 1 else f"Part{label}_{i:03}"
        module = path.with_name(f"{name}.lean")
        header = f"""module

{imports}

@[expose] public section
namespace BinaryDeletion.BD01

open CliqueSearch
{OPTIONS}

"""
        staging = module.with_suffix(".lean.tmp")
        staging.write_text(header + fragment + "\n\nend BinaryDeletion.BD01\n", encoding="utf-8", newline="\n")
        staging.replace(module)
        imports = f"public import BinaryDeletionFormalization.SearchProofs.{name}"
    return len(fragments)
