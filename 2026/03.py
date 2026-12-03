with open("./2026/resources/3.txt") as f:
    lines = f.read().splitlines()


def part_1() -> None:
    grid = [[char == "#" for char in line] for line in lines]
    width, height = len(grid[0]), len(grid)
    total = 0
    for row, line in enumerate(grid):
        for col, tree in enumerate(line):
            if not tree:
                continue
            for side in range(1, min(height - row, width - col)):
                if line[col + side] and grid[row + side][col] and grid[row + side][col + side]:
                    total += 1
    print(total)


def part_2() -> None:
    grid = [[char == "#" for char in line] for line in lines]
    width, height = len(grid[0]), len(grid)
    total = 0
    for row, line in enumerate(grid):
        for col, tree in enumerate(line):
            if not tree:
                continue
            for drow in range(min(height - row, col + 1)):
                for dcol in range(1, min(width - col, height - row - drow)):
                    if (
                        grid[row + drow][col + dcol]
                        and grid[row + drow + dcol][col + dcol - drow]
                        and grid[row + dcol][col - drow]
                    ):
                        total += 1
    print(total)
