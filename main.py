import os
line = "At 3%, my phone stopped being a smartphone and became a hostage negotiator: 'One charger, no sudden moves, and nobody opens Maps.'"
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(len(line), line)
