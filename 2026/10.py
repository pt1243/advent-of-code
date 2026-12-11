import heapq
from collections import defaultdict, deque

with open("./2026/resources/10.txt") as f:
    text = f.read()


type Pos = tuple[int, int]


def process_region(region: list[str]) -> tuple[list[Pos], set[Pos], list[dict[Pos, int]]]:
    offsets = ((-1, 0), (0, 1), (1, 0), (0, -1))

    robot_start_locations = []
    shelter_locations = []
    empty_space = set()
    for row, line in enumerate(region):
        for col, char in enumerate(line):
            if char == "#":
                continue
            if char == "@":
                robot_start_locations.append((row, col))
            if char == "S":
                shelter_locations.append((row, col))
            empty_space.add((row, col))

    distances = []
    for shelter_location in shelter_locations:
        d = {}
        queue = deque([(shelter_location, 0)])
        while queue:
            (row, col), distance = queue.popleft()
            d[row, col] = distance
            for drow, dcol in offsets:
                if (new := (row + drow, col + dcol)) in empty_space and new not in d:
                    queue.append((new, distance + 1))
        distances.append(d)

    return robot_start_locations, empty_space, distances


def part_1() -> None:
    prod = 1
    for region in text.split("\n\n"):
        robot_start_locations, _, distances = process_region(region.splitlines())
        region_total = sum(d[start] for start, d in zip(robot_start_locations, distances))
        prod *= region_total
    print(prod)


def part_2() -> None:
    prod = 1
    offsets = ((-1, 0), (0, 1), (1, 0), (0, -1))
    type State = tuple[Pos, ...]

    for region in text.split("\n\n"):
        robot_start_locations, empty_space, distances = process_region(region.splitlines())

        start = tuple(robot_start_locations)
        g_score = defaultdict[State, int](lambda: 10**12)
        g_score[start] = 0
        f_score = defaultdict[State, int](lambda: 10**12)
        f_score[start] = max(d[r] for r, d in zip(start, distances))

        open_set = [(0, start)]
        max_length = 0
        while open_set:
            _, current = heapq.heappop(open_set)
            max_length = max(max_length, g_score[current])
            if all(d[r] == 0 for r, d in zip(current, distances)):
                prod *= g_score[current]
                break
            tentative_g_score = g_score[current] + 1
            for drow, dcol in offsets:
                new = tuple(
                    new_r if (new_r := (row + drow, col + dcol)) in empty_space else (row, col) for row, col in current
                )
                if tentative_g_score < g_score[new]:
                    g_score[new] = tentative_g_score
                    f_score[new] = tentative_g_score + max(d[r] for r, d in zip(new, distances))
                    heapq.heappush(open_set, (f_score[new], new))

    print(prod)
