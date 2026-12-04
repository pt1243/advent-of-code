with open("./2026/resources/4.txt") as f:
    barcodes = f.read().strip()


def find_length(barcode: str) -> int:
    for length in range(1, len(barcode) + 1):
        if not any(len(set(barcode[pos::length]) - {"?"}) > 1 for pos in range(length)):
            return length
    assert False  # we will never reach this point


def part_1() -> None:
    print(sum(find_length(barcode) for barcode in barcodes.splitlines()))


def part_2() -> None:
    print(find_length(barcodes.replace("\n", "")))
