"""Patch all remaining bugs in notebook 03_advanced_analytics.ipynb."""
import json, os

NB_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "notebooks")
path = os.path.join(NB_DIR, "03_advanced_analytics.ipynb")

with open(path, "r", encoding="utf-8") as f:
    nb = json.load(f)

# Fixes: (old_snippet, new_snippet)
fixes = [
    # Fix 1: CLV groupby KeyError — clv_df already has 'segment' via rfm_base,
    # the extra merge creates segment_x/segment_y. Remove the redundant merge.
    (
        """clv_summary = (
    clv_df.merge(rfm_base[['customer_id','segment']], on='customer_id')
    .groupby('segment')""",
        """clv_summary = (
    clv_df
    .groupby('segment')"""
    ),
]

changes = 0
for cell in nb["cells"]:
    if cell["cell_type"] != "code":
        continue
    src = "".join(cell["source"])
    for old, new in fixes:
        if old in src:
            src = src.replace(old, new)
            changes += 1
            print(f"  ✓ Fixed: {old[:70].strip()}...")
    cell["source"] = list(src.splitlines(keepends=True))

with open(path, "w", encoding="utf-8") as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)

# Validate JSON
with open(path, "r", encoding="utf-8") as f:
    json.load(f)

print(f"\n✓ Applied {changes} fix(es). Notebook JSON is valid.")
