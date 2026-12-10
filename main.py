import os

ENTRY = "Don't worry about me — my soil's only cracked deep enough to lose a coin in."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
