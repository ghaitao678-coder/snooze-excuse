import os

LINE = "Five more minutes — in my dream I finally have a six-pack and a boss who apologizes first, and I refuse to clock out early."

assert 1 <= len(LINE) <= 200, len(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
