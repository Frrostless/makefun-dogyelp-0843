import os

ENTRY = '2 stars: the suitcase came out at 7, by 7:04 I was sitting in it; he packed around me for 3 days and called that "almost ready."'

assert 1 <= len(ENTRY) <= 199, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
