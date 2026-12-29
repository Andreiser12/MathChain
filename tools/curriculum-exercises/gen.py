"""Writes the exercises defined in content_*.py into the curriculum JSON files.

    python gen.py [module ...]     # default: every content_*.py module

Only formulas defined in the content modules are touched; every other formula keeps its exercises.
Also writes checks.json (the sympy cross-checks used by verify.py).
"""
import importlib
import json
import pathlib
import sys

import exlib

HERE = pathlib.Path(__file__).resolve().parent
CURRICULUM = HERE.parent.parent / "Mathchain.Blazor" / "wwwroot" / "data" / "curriculum"


def main(modules):
    if not modules:
        modules = sorted(p.stem for p in HERE.glob("content_*.py"))
    for module in modules:
        importlib.import_module(module)

    remaining = set(exlib.FORMULAS)
    all_checks = {}
    touched_files = 0

    for path in sorted(CURRICULUM.glob("*.json")):
        if path.name == "manifest.json":
            continue
        document = json.loads(path.read_text(encoding="utf-8"))
        changed = False
        for formula in document.get("formulas", []):
            code = formula.get("id")
            if code in exlib.FORMULAS:
                formula["exercises"] = exlib.export(code)
                all_checks[code] = exlib.checks(code)
                remaining.discard(code)
                changed = True
        if changed:
            path.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
            touched_files += 1

    if remaining:
        raise SystemExit(f"formulas not found in any curriculum file: {sorted(remaining)}")

    checks_path = HERE / "checks.json"
    existing = json.loads(checks_path.read_text(encoding="utf-8")) if checks_path.exists() else {}
    existing.update(all_checks)
    checks_path.write_text(json.dumps(existing, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"formulas written: {len(all_checks)}, files touched: {touched_files}")


if __name__ == "__main__":
    main(sys.argv[1:])
