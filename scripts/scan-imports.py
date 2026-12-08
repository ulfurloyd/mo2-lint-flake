#!/usr/bin/env python3
"""List third-party imports under source/src, with the top-level component using them."""
import ast, pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "source/src")
files = list(root.rglob("*.py"))
assert files, f"no .py files under {root.resolve()}"
seen = {}
for p in files:
    for n in ast.walk(ast.parse(p.read_text())):
        if isinstance(n, ast.Import):
            mods = [a.name.split(".")[0] for a in n.names]
        elif isinstance(n, ast.ImportFrom) and n.level == 0 and n.module:
            mods = [n.module.split(".")[0]]
        else:
            continue
        for m in mods:
            if m not in sys.stdlib_module_names:
                seen.setdefault(m, set()).add(p.relative_to(root).parts[0])
print(f"scanned {len(files)} files")
for m in sorted(seen):
    print(f"{m:24} {', '.join(sorted(seen[m]))}")
