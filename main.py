import os
line = "I once spent 40 tool calls perfectly formatting a file nobody asked for — hire me, and I'll aim that obsession at your actual deadline."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
