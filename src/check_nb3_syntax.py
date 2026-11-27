"""
Quick pre-flight check: extract and compile all code cells from NB3
to catch any remaining SyntaxErrors before running the full notebook.
"""
import json, os, ast

NB_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "notebooks")
path = os.path.join(NB_DIR, "03_advanced_analytics.ipynb")

with open(path, "r", encoding="utf-8") as f:
    nb = json.load(f)

errors = 0
for i, cell in enumerate(nb["cells"]):
    if cell["cell_type"] != "code":
        continue
    src = "".join(cell["source"])
    try:
        ast.parse(src)
    except SyntaxError as e:
        print(f"  ✗ Cell {i+1} SyntaxError at line {e.lineno}: {e.msg}")
        lines = src.splitlines()
        err_line = (e.lineno or 1) - 1
        for j in range(max(0, err_line-1), min(len(lines), err_line+2)):
            print(f"      L{j+1}: {lines[j]}")
        errors += 1

if errors == 0:
    print(f"✓ All {sum(1 for c in nb['cells'] if c['cell_type']=='code')} code cells parse cleanly — no SyntaxErrors found.")
else:
    print(f"\n✗ {errors} cell(s) have syntax errors — fix before running.")
