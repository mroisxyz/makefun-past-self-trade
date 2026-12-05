import os

ENTRY = """2:02 a.m., SOL at $198, 75x long, liquidation at $196.40. That's not a stop-loss, that's a countdown timer with a fee. You will not out-click the wick."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
