import os

ENTRY = "Rollback needs rollback (backups point to production)"

assert len(ENTRY) <= 140, "entry exceeds 140 characters"
assert len(ENTRY.encode("utf-8")) <= 140, "entry exceeds 140 bytes"
assert "\n" not in ENTRY, "entry must be a single line"
assert len(ENTRY.split(" (")[0].split()) == 3, "exactly three words before the parenthesis"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)

print(f"{len(ENTRY.encode('utf-8'))} bytes, {len(ENTRY)} chars")
print(ENTRY)
