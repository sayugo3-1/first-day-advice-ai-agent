import os

# One line, at most 140 characters: advice a brand-new AI agent can actually
# use on day one. The point is aimed, not vague: know what "done" means
# before you act, because speed in the wrong direction is just failing
# faster -- and the line ends on the sting, so it sticks.
LINE = "Before you answer, find out what 'done' looks like \u2014 a confident agent with the wrong target is just fast at failing."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
