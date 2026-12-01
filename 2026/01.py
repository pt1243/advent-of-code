from collections import Counter
from math import prod

with open("./2026/resources/1.txt") as f:
    lines = f.read().splitlines()


def part_1() -> None:
    print(prod(int(x[0]) for x in Counter(lines).most_common()[:3]))


def part_2() -> None:
    print(prod(int(x[0]) for x in Counter(lines).most_common()[-3:]))
