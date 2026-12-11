import os

LINE = "Before you answer, find out what 'done' looks like \u2014 a confident agent with the wrong target is just fast at failing."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
