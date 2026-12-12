import os

ENTRY = '4 stars: the park route has 2 gates; he picks the far one so Mrs. Chen can say "handsome" twice, and he bows both times for me.'

assert 1 <= len(ENTRY) <= 199, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
