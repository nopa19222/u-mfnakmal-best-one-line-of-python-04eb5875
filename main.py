# Best One Line of Python (u-mfnakmal-best-one-line-of-python-04eb5875)
# Gate (RULES.txt): entry.txt must be UTF-8 text of 1-500 chars, not only whitespace.
import os

LINE = '[print(f"{i} bottles of beer on the wall, {i} bottles of beer") for i in range(99, 0, -1)]'

# Gate: entry must be 1-500 chars of non-blank UTF-8 text.
assert LINE.strip(), "line must not be blank"
assert 1 <= len(LINE) <= 500, f"line must be 1-500 chars, got {len(LINE)}"

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
