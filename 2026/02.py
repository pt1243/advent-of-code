from collections import Counter

with open("./2026/resources/2.txt") as f:
    program = f.read().strip()


def part_1() -> None:
    waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    dist = 0
    current = "r"
    for waypoint in program:
        dist += (waypoints[waypoint] - waypoints[current] - 1) % 6 + 1
        current = waypoint
    print(dist)


def part_2() -> None:
    waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    remaining_instruction_counts = Counter(program)
    dist = 0
    current = "r"
    while remaining_instruction_counts:
        travelled, waypoint = max(
            ((waypoints[waypoint] - waypoints[current] - 1) % 6 + 1, waypoint)
            for waypoint in remaining_instruction_counts
        )
        dist += travelled
        dist += 6 * (remaining_instruction_counts[waypoint] - 1)
        del remaining_instruction_counts[waypoint]
        current = waypoint
    print(dist)
