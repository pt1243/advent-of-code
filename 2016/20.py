import numpy as np

with open("./2016/resources/20.txt") as f:
    lines = f.read().splitlines()


def part_1() -> None:
    arr = np.ones(2**32, dtype=np.int8)
    ranges = (tuple(int(val) for val in line.split("-")) for line in lines)
    for lower, upper in ranges:
        arr[lower : upper + 1] = 0
    print(arr.argmax())


def part_2() -> None:
    arr = np.ones(2**32, dtype=np.int8)
    ranges = (tuple(int(val) for val in line.split("-")) for line in lines)
    for lower, upper in ranges:
        arr[lower : upper + 1] = 0
    print(arr.sum())
