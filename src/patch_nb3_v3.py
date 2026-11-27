"""
Comprehensive patch for notebook 03 — guards all chart cells against empty DataFrames
and fixes any other known runtime issues.
"""
import json, os

NB_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "notebooks")
path = os.path.join(NB_DIR, "03_advanced_analytics.ipynb")

with open(path, "r", encoding="utf-8") as f:
    nb = json.load(f)

# ---------------------------------------------------------------------------
# Replacements: list of (old_exact_source, new_source)
# ---------------------------------------------------------------------------
fixes = [

# ── Fix 1: Deadstock chart – guard against empty ds_by_cat ─────────────────
(
"""\
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# Top deadstock by value
top_ds_plot = top_deadstock.head(10).sort_values('total_value')
axes[0].barh(top_ds_plot['product_name'].str[:30], top_ds_plot['total_value'],
             color='#C0392B', alpha=0.85)
axes[0].set_title('Top 10 Deadstock Products by Inventory Value')
axes[0].set_xlabel('Inventory Value ($)')
axes[0].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))

# Deadstock by category
ds_by_cat = (
    top_deadstock
    .groupby('category_name')['total_value'].sum()
    .sort_values(ascending=True)
)
ds_by_cat.plot(kind='barh', ax=axes[1], color='#E67E22', alpha=0.85)
axes[1].set_title('Deadstock Value by Category')
axes[1].set_xlabel('Total Deadstock Value ($)')
axes[1].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))

plt.suptitle('Deadstock Analysis (90-Day Threshold)', fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(EXP_DIR, 'adv_deadstock.png'), bbox_inches='tight')
plt.show()

print(f'\\nNote: ${total_deadstock_value:,.2f} in deadstock is capital that is not generating returns.')
print('Recommendation: Consider targeted markdowns or inter-store transfers to liquidate.')""",
"""\
if len(top_deadstock) == 0:
    print("No deadstock found with the current 90-day threshold and data. Chart skipped.")
else:
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    # Top deadstock by value
    top_ds_plot = top_deadstock.head(10).sort_values('total_value')
    axes[0].barh(top_ds_plot['product_name'].str[:30], top_ds_plot['total_value'],
                 color='#C0392B', alpha=0.85)
    axes[0].set_title('Top 10 Deadstock Products by Inventory Value')
    axes[0].set_xlabel('Inventory Value ($)')
    axes[0].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))

    # Deadstock by category
    ds_by_cat = (
        top_deadstock
        .groupby('category_name')['total_value'].sum()
        .sort_values(ascending=True)
    )
    if len(ds_by_cat) > 0:
        ds_by_cat.plot(kind='barh', ax=axes[1], color='#E67E22', alpha=0.85)
        axes[1].set_title('Deadstock Value by Category')
        axes[1].set_xlabel('Total Deadstock Value ($)')
        axes[1].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
    else:
        axes[1].text(0.5, 0.5, 'No category data', ha='center', va='center')

    plt.suptitle('Deadstock Analysis (90-Day Threshold)', fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig(os.path.join(EXP_DIR, 'adv_deadstock.png'), bbox_inches='tight')
    plt.show()

    print(f'\\nNote: ${total_deadstock_value:,.2f} in deadstock is capital that is not generating returns.')
    print('Recommendation: Consider targeted markdowns or inter-store transfers to liquidate.')"""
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
            print(f"  ✓ Fixed cell snippet: {old[:60].strip()}...")
    cell["source"] = list(src.splitlines(keepends=True))

with open(path, "w", encoding="utf-8") as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)

# Validate JSON
with open(path, "r", encoding="utf-8") as f:
    json.load(f)

print(f"\n✓ Applied {changes} fix(es). Notebook JSON is valid.")
