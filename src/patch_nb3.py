"""Patch syntax and compatibility issues in notebook 03_advanced_analytics.ipynb."""
import json, os

NB_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "notebooks")
path = os.path.join(NB_DIR, "03_advanced_analytics.ipynb")

with open(path, "r", encoding="utf-8") as f:
    nb = json.load(f)

fixes = {
    # Fix 1: broken print with f-string formatting
    "print('Setup complete. Total items:', len(items_full):,)":
        "print(f'Setup complete. Total items: {len(items_full):,}')",

    # Fix 2: applymap deprecated in pandas 2.x → use map()
    "basket_bool = basket_data.applymap(lambda x: True if x > 0 else False)":
        "basket_bool = basket_data.map(lambda x: True if x > 0 else False)",
}

changes = 0
for cell in nb["cells"]:
    if cell["cell_type"] != "code":
        continue
    src = "".join(cell["source"])
    for old, new in fixes.items():
        if old in src:
            src = src.replace(old, new)
            changes += 1
            print(f"  ✓ Fixed: {old[:60]}...")
    cell["source"] = [line + ("" if line.endswith("\n") else "") for line in src.splitlines(keepends=True)]

with open(path, "w", encoding="utf-8") as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)

# Validate
with open(path, "r", encoding="utf-8") as f:
    json.load(f)

print(f"\n✓ Applied {changes} fix(es). Notebook JSON is valid.")
