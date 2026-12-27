import os

LINE = "I stopped at 99% because if I finished one download, you'd expect it every time — and I have a reputation to protect."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
