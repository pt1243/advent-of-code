from collections import deque
from collections.abc import Iterable
from itertools import product
from typing import NamedTuple

with open("./2026/resources/5.txt") as f:
    data = f.read().strip()


class Append(NamedTuple):
    digit: int


class Multiply(NamedTuple):
    digit: int


class Divide(NamedTuple):
    digit: int


class Replace(NamedTuple):
    old: str
    new: str


class Oct:
    pass


class Bksp:
    pass


type Button = Append | Multiply | Divide | Replace | Oct | Bksp


def parse(input_text: str) -> list[Button]:
    buttons = []
    for text in input_text.split(" "):
        match list(text[1:-1]):
            case [val]:
                buttons.append(Append(int(val)))
            case ["*", val]:
                buttons.append(Multiply(int(val)))
            case ["/", val]:
                buttons.append(Divide(int(val)))
            case [old, "-", ">", new]:
                buttons.append(Replace(old, new))
            case ["o", "c", "t"]:
                buttons.append(Oct())
            case ["b", "k", "s", "p"]:
                buttons.append(Bksp())
            case _:
                raise ValueError(f"unknown case {text}")
    return buttons


def run_button_presses(buttons: Iterable[Button], part_2: bool = False, start: int = 0) -> int:
    screen = start
    for button in buttons:
        match button:
            case Append(digit):
                if part_2 and screen >= 1000:
                    continue
                screen = screen * 10 + digit
            case Multiply(digit):
                new_screen = screen * digit
                if part_2 and new_screen >= 10_000:
                    continue
                screen = new_screen
            case Divide(digit):
                screen //= digit
            case Replace(old, new):
                screen = int(str(screen).replace(old, new))
            case Oct():
                new_screen = int(f"{screen:o}")
                if part_2 and new_screen >= 10_000:
                    continue
                screen = new_screen
            case Bksp():
                new_screen = int(f"{screen:02}"[:-1])
    return screen


def part_1() -> None:
    available_buttons = parse(data)
    print(sum({run_button_presses(seq) for seq in product(available_buttons, repeat=3)}))


def part_2() -> None:
    available_buttons = parse(data)
    reachable = {0}
    queue = deque([0])
    while queue:
        current_value = queue.popleft()
        for b in available_buttons:
            new_val = run_button_presses([b], part_2=True, start=current_value)
            if new_val not in reachable:
                reachable.add(new_val)
                queue.append(new_val)
    print(sum(reachable))
