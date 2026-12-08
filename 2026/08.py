import math

with open("./2026/resources/8.txt") as f:
    lines = f.read().splitlines()


def get_char_at_index(i: int, seed: str) -> str:
    if i < len(seed):
        return seed[i]
    # x is the "fake" index (ignoring the initial seed length), to figure out which step the character is added in
    x = i - len(seed) + 1  # one-indexed
    # the chars up to position x are created by the step with the smallest n such that n * (n + 1) / 2 >= x
    # n^2 + n - 2x >= 0 --> n = ceil(-1/2 + sqrt(1 + 8x)/2)
    n = math.ceil(-1 / 2 + math.sqrt(1 + 8 * x) / 2)
    # step n selects characters at indices [n - 1, 2n - 2]
    # find the "relative index" in step n: subtract the number of characters after step n - 1
    relative_index = x - ((n - 1) * n // 2)  # one-indexed
    # compute the relative index in the source; flip
    source_relative_index = n - relative_index  # zero-indexed
    actual_index = n - 1 + source_relative_index
    return get_char_at_index(actual_index, seed)


def part_1() -> None:
    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1])
    length = int(lines[2].split()[-1])

    print("".join(get_char_at_index(start - 1 + i, seed) for i in range(length)))


def part_2() -> None:
    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1])
    length = int(lines[2].split()[-1])

    start += 100000000000000
    print("".join(get_char_at_index(start - 1 + i, seed) for i in range(length)))
