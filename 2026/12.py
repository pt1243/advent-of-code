import heapq
from collections import defaultdict, deque
from functools import cache

with open("./2026/resources/12.txt") as f:
    text = f.read()

type Distance = int | None
type Distances = list[tuple[Distance, ...]]


def part_1() -> None:
    offsets = ((-1, 0), (0, 1), (1, 0), (0, -1))
    recursive_templates = {}
    mundane_distances = defaultdict[str, Distances](list)

    for room_group in text.split("\n\n\n"):
        room = room_group.split("\n\n")
        room_name = room[0][6:7]
        recursive_mode = room[1].splitlines()
        recursive_templates[room_name] = recursive_mode

        mundane_mode = room[2].splitlines()
        size = len(mundane_mode)
        positions = deque(((0, size // 2), (size // 2, size - 1), (size - 1, size // 2), (size // 2, 0)))

        for start_point in tuple(positions):
            d = {}
            queue = deque([(start_point, 0)])
            while queue:
                (row, col), dist = queue.popleft()
                d[row, col] = dist
                for drow, dcol in offsets:
                    if not (0 <= row + drow < size and 0 <= col + dcol < size):
                        continue
                    if mundane_mode[row + drow][col + dcol] == "." and (new := (row + drow, col + dcol)) not in d:
                        queue.append((new, dist + 1))
            mundane_distances[room_name].append(tuple(d.get(positions[i]) for i in range(1, 4)))
            positions.rotate(-1)

    @cache
    def calculate_internal_distances(room: str, depth: int) -> Distances:
        # note that pathfinding(room, depth, start, end) == pathfinding(room, depth, end, start): consistently choose x
        # to be the smaller of the two sides to reduce the amount of work done
        return [
            (pathfinding(room, depth, 0, 1), pathfinding(room, depth, 0, 2), pathfinding(room, depth, 0, 3)),
            (pathfinding(room, depth, 1, 2), pathfinding(room, depth, 1, 3), pathfinding(room, depth, 0, 1)),
            (pathfinding(room, depth, 2, 3), pathfinding(room, depth, 0, 2), pathfinding(room, depth, 1, 2)),
            (pathfinding(room, depth, 0, 3), pathfinding(room, depth, 1, 3), pathfinding(room, depth, 2, 3)),
        ]

    index_positions = (0, size, 2 * size - 1, size - 1)

    @cache
    def pathfinding(room: str, depth: int, start_edge: int, end_edge: int) -> int | None:
        start = (index_positions[start_edge], index_positions[(start_edge + 1) % 4])
        end = (index_positions[end_edge], index_positions[(end_edge + 1) % 4])
        template = recursive_templates[room]
        if depth == 0:
            internal_distances_lookup = mundane_distances
        else:
            internal_distances_lookup = {
                internal: calculate_internal_distances(internal, depth - 1) for internal in {*row for row in template}
            }

        dist = defaultdict[tuple[int, int], int](lambda: 10**20)
        dist[start] = 0
        open_set = [(0, start)]
        while open_set:
            d, current = heapq.heappop(open_set)
            if current == end:
                return d
            possibilities_and_distances = []
            row, col = current
            internal_distances = internal_distances_lookup[template[row // 2][col // 2]]
            if row % 2 == 0 and col % 2 == 0:  # top left of rotated
                possibilities_and_distances.append(((row, col + 1), internal_distances[3][0]))
                possibilities_and_distances.append(((row + 1, col + 1), internal_distances[3][1]))
                possibilities_and_distances.append(((row + 1, col), internal_distances[3][2]))
                if col > 0:  # left
                    possibilities_and_distances.append(((row + 1, col - 1), 1))
            elif row % 2 == 0 and col % 2 == 1:  # top right of rotated
                possibilities_and_distances.append(((row + 1, col), internal_distances[0][0]))
                possibilities_and_distances.append(((row + 1, col - 1), internal_distances[0][1]))
                possibilities_and_distances.append(((row, col - 1), internal_distances[0][2]))
                if row > 0:  # above
                    possibilities_and_distances.append(((row - 1, col - 1), 1))
            elif row % 2 == 1 and col % 2 == 0:  # bottom left of rotated
                possibilities_and_distances.append(((row - 1, col), internal_distances[2][0]))
                possibilities_and_distances.append(((row - 1, col + 1), internal_distances[2][1]))
                possibilities_and_distances.append(((row, col + 1), internal_distances[2][2]))
                if row < 2 * (size - 1):  # below
                    possibilities_and_distances.append(((row + 1, col + 1), 1))
            else:  # bottom right of rotated
                possibilities_and_distances.append(((row, col - 1), internal_distances[1][0]))
                possibilities_and_distances.append(((row - 1, col - 1), internal_distances[1][1]))
                possibilities_and_distances.append(((row - 1, col), internal_distances[1][2]))
                if col < 2 * (size - 1):  # right
                    possibilities_and_distances.append(((row - 1, col + 1), 1))
            current_dist = dist[current]
            for new, d in possibilities_and_distances:
                if d is None:
                    continue
                if (new_dist := current_dist + d) < dist[new]:
                    dist[new] = new_dist
                    heapq.heappush(open_set, (new_dist, new))
        return None

    print(pathfinding("T", 8, 3, 1))
