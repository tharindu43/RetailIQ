"""Fix JSON corruption in notebooks 02 and 03.

The metadata field contains a literal escaped string instead of a proper JSON object.
This script reads each notebook as raw text, repairs the metadata block, and validates
the resulting JSON before saving.
"""
import json
import re
import os

NOTEBOOKS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "notebooks")

GOOD_METADATA = '''"metadata": {
  "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
  "language_info": {"name": "python", "version": "3.12.10"}
 },'''

# Pattern that matches the broken escaped-string metadata line
BAD_PATTERN = re.compile(
    r'"metadata":\s*\\n.*?\\n\s*\},'  ,
    re.DOTALL
)

files = ["02_exploratory_data_analysis.ipynb", "03_advanced_analytics.ipynb"]

for fname in files:
    path = os.path.join(NOTEBOOKS_DIR, fname)
    with open(path, "r", encoding="utf-8") as f:
        raw = f.read()

    # Locate the bad metadata line and replace it
    fixed = BAD_PATTERN.sub(GOOD_METADATA, raw)

    if fixed == raw:
        # Try a simpler approach: find the exact problematic line
        lines = raw.splitlines(keepends=True)
        new_lines = []
        for line in lines:
            # Detect lines where "metadata" value is a backslash-escaped JSON string
            if '"metadata":' in line and '\\\\n' in line or ('"metadata":' in line and r'\n' in line and 'kernelspec' in line):
                new_lines.append(' ' + GOOD_METADATA + '\n')
            else:
                new_lines.append(line)
        fixed = "".join(new_lines)

    # Validate JSON
    try:
        nb = json.loads(fixed)
        with open(path, "w", encoding="utf-8") as f:
            f.write(fixed)
        print(f"  ✓ Fixed and validated: {fname}")
    except json.JSONDecodeError as e:
        print(f"  ✗ STILL invalid JSON: {fname}")
        print(f"    Error: {e}")
        # Show context around error
        err_line = e.lineno
        lines = fixed.splitlines()
        for i in range(max(0, err_line-3), min(len(lines), err_line+2)):
            print(f"    L{i+1}: {lines[i][:120]}")
