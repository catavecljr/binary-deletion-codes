"""Source transformations shared by the BD-01 proof builders."""


def split_imports(source):
    """Separate the generated leading imports from the declaration body."""
    lines = source.splitlines()
    imports = []
    for index, line in enumerate(lines):
        if not line.startswith("import "):
            return imports, "\n".join(lines[index:])
        imports.append(line.split()[1])
    return imports, ""


def joined_manifest(root, entries):
    """Route a merged branch through the modules its forwarding source imports."""
    modules = {name: (deps, phase) for name, deps, phase in entries}
    for path in sorted(root.glob("BD01MergedSubtree*.lean")):
        aggregate = path.stem
        target = aggregate.replace("BD01MergedSubtree", "BD01Subtree", 1)
        if target not in modules:
            continue
        forwarding = (root / f"{target}.lean").read_text(encoding="utf-8").strip()
        if forwarding != f"import {aggregate}":
            continue
        dependencies, _ = split_imports(path.read_text(encoding="utf-8"))
        modules[aggregate] = ([name for name in dependencies if name in modules], "join")
        modules[target] = ([aggregate], "join")
    return modules


def prerequisites(modules, target):
    """Return the actual dependency closure including the target itself."""
    pending = [target]
    visited = set()
    while pending:
        name = pending.pop()
        if name not in visited:
            visited.add(name)
            pending.extend(modules[name][0])
    return visited


def with_balanced_evaluator(name, source):
    """Keep the statement and switch finite checks to the equivalent evaluator."""
    if not source.startswith("import FrozenWide\n"):
        return source
    if name.startswith("BD01Leaf"):
        result = source.replace(
            " := by decide +kernel",
            " := by rw [← BinaryDeletion.FrozenWideBalanced.node_eq]; decide +kernel",
        )
    elif name.startswith("BD01Subtree"):
        first = "branch_of_walk (by decide +kernel) (by decide) (by decide +kernel)"
        if first not in source:
            return source
        result = source.replace(
            first,
            "branch_of_walk (by decide +kernel) (by decide)\n"
            "    (by rw [← BinaryDeletion.FrozenWideBalanced.small_eq]; decide +kernel)",
            1,
        ).replace(
            ") (by decide +kernel) (by decide +kernel) bd01At",
            ")\n    (by rw [← BinaryDeletion.FrozenWideBalanced.uncovered_eq]; decide +kernel)\n"
            "    (by rw [← BinaryDeletion.FrozenWideBalanced.schedule_eq]; decide +kernel) bd01At",
            1,
        )
    else:
        return source
    return result.replace("import FrozenWide\n", "import FrozenWideBalancedCorrect\n", 1)


def merged_source(root, modules):
    """Combine dependency-ordered proof bodies while preserving theorem names."""
    internal = set(modules)
    imports = set()
    bodies = []
    for name in modules:
        source = (root / f"{name}.lean").read_text(encoding="utf-8")
        dependencies, body = split_imports(with_balanced_evaluator(name, source))
        imports.update(dependencies)
        bodies.append(f"-- Source module: {name}\n{body}")
    return "".join(f"import {name}\n" for name in sorted(imports - internal)) + "\n\n".join(bodies) + "\n"
