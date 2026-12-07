import numpy as np

with open("./2026/resources/7.txt") as f:
    input_text = f.read()


def find_coordinates(target: str) -> tuple[int, int]:
    split_lines = input_text.splitlines()
    all_locations = sorted({c for c in input_text.split() if c.isupper()}, key=lambda c: "" if c == target else c)
    indices = {c: i for i, c in enumerate(all_locations)}
    m, n = len(split_lines), len(indices)
    Ax = np.zeros((m, n))
    Ay = np.zeros((m, n))
    bx = np.zeros(m)
    by = np.zeros(m)

    for i, line in enumerate(split_lines):
        split = line.split()
        A_col = indices[split[0]]
        if "is at" in line:
            # A = x
            rhs_vals = list(map(int, split[3].split(",")))
            Ax[i, A_col] = 1
            bx[i] = rhs_vals[0]
            Ay[i, A_col] = 1
            by[i] = rhs_vals[1]
        elif "from" in line:
            # A is dx from B -> A = B + dx -> A - B = dx
            B_col = indices[split[4]]
            rhs_vals = list(map(int, split[2].split(",")))
            Ax[i, [A_col, B_col]] = [1, -1]
            bx[i] = rhs_vals[0]
            Ay[i, [A_col, B_col]] = [1, -1]
            by[i] = rhs_vals[1]
        else:
            # A is between B and C -> A = (B + C) / 2 -> A - B/2 - C/2 = 0
            B_col = indices[split[3]]
            C_col = indices[split[5]]
            Ax[i, [A_col, B_col, C_col]] = [1, -0.5, -0.5]
            Ay[i, [A_col, B_col, C_col]] = [1, -0.5, -0.5]

    x_coord = int(np.round(np.linalg.lstsq(Ax, bx.reshape(-1, 1))[0][0, 0]))
    y_coord = int(np.round(np.linalg.lstsq(Ay, by.reshape(-1, 1))[0][0, 0]))
    return x_coord, y_coord


def part_1() -> None:
    x, y = find_coordinates("SHOVEL")
    print(f"{x},{y}")


def part_2() -> None:
    x, y = find_coordinates("X")
    print(f"{x},{y}")
