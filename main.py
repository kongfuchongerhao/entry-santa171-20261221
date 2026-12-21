import os

# Santa at the door: the reindeer unionized over the naughty list.
# Single doorstep line, 118 characters.
LINE = (
    "Ho ho -- sorry I'm late; the reindeer found my naughty list, "
    "unionized over overtime, and demanded carrots in writing."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
