import os

ENTRY = """You're about to buy the top because a man in Discord called it "generational." He bought at 4 cents. You're at 41. Close the app."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
