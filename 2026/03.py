with open("./2026/resources/3.txt") as f:
    lines = f.read().splitlines()


def part_1() -> None:
    trees = [(row, col) for row, line in enumerate(lines) for col, char in enumerate(line) if char == "#"]
    trees_set = set(trees)
    total = 0
    for i, (row, col) in enumerate(trees):
        for other_row, other_col in trees[i + 1 :]:
            if other_row > row:
                break
            side = other_col - col
            if (row + side, col) in trees_set and (row + side, other_col) in trees_set:
                total += 1
    print(total)


def part_2() -> None:
    trees = [(row, col) for row, line in enumerate(lines) for col, char in enumerate(line) if char == "#"]
    trees_set = set(trees)
    total = 0
    for i, (row, col) in enumerate(trees):
        for other_row, other_col in trees[i + 1 :]:
            dcol = other_col - col
            if dcol <= 0:
                continue
            drow = other_row - row
            if (row + drow + dcol, col + dcol - drow) in trees_set and (row + dcol, col - drow) in trees_set:
                total += 1
    print(total)
