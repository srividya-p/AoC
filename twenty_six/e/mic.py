from itertools import product
from pathlib import Path

from twenty_six.timer import timeit


def apply_button(val: int, cmd: str) -> int:
    match cmd:
        case "[oct]":
            return int(oct(val)[2:])
        case "[*5]":
            return val * 5
        case "[bksp]":
            return val // 10
        case "[1->9]":
            return int(str(val).replace("1", "9"))
        case "[6]":
            return int(f"{val}6") if val != 0 else 6
        case "[*7]":
            return val * 7
        case "[0->7]":
            return int(str(val).replace("0", "7"))
        case "[/3]":
            return val // 3
        case "[1]":
            return int(f"{val}1") if val != 0 else 1
        case _:
            raise ValueError(f"Unknown button: {cmd}")


@timeit
def microwave1(buttons):
    buttons = buttons[0].split(" ")
    nums = set()
    screen = 0
    
    for k in range(4):
        for press in product(buttons, repeat=k):
            screen = 0
            for cmd in press:
                screen = apply_button(screen, cmd)
                nums.add(screen)
                
    return sum(nums)


@timeit
def microwave2(buttons):
    buttons = buttons[0].split(" ")

    visited = {0}
    current = {0}

    while current:
        next_current = set()
        for screen in current:
            for cmd in buttons:
                maybe = apply_button(screen, cmd)
                if len(str(maybe)) <= 4 and maybe not in visited:
                    visited.add(maybe)
                    next_current.add(maybe)
        current = next_current

    return sum(visited)



if __name__ == "__main__":
    buttons = None
    with open(Path(__file__).parent / "in.txt", "r") as file:
        buttons = file.read().strip().split("\n")

    print(microwave1(buttons))
    print(microwave2(buttons))