import os

ENTRY = "No rush — my soil's only cracked wide enough to swallow a coin whole."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
