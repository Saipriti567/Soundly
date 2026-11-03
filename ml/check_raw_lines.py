
from pathlib import Path

path = Path("dataset/original/raw.meta.tsv")

line_numbers = [4250, 29453, 29456]

with open(path, "r", encoding="utf-8") as f:
    lines = f.readlines()

for number in line_numbers:
    print(f"\nLine {number}:")
    print(repr(lines[number - 1]))
