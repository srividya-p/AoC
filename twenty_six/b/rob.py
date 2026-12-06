from pathlib import Path

from twenty_six.timer import timeit


@timeit
def waypoints1(program):
    program = program[0]
    path = "roygbv" * len(program)

    pi = 0
    distance = 0

    for c in program:
        spi = pi

        if path[pi] == c:
            pi += 1

        while path[pi] != c:
            pi += 1
        
        distance += (pi - spi)

    return distance


@timeit
def waypoints2(program):
    program = program[0]

    reorg = ""

    reorg += program.count('r') * 'r'
    reorg += program.count('v') * 'v'
    reorg += program.count('b') * 'b'
    # No 'g' in input
    reorg += program.count('y') * 'y'
    reorg += program.count('o') * 'o'

    return waypoints1([reorg])


if __name__ == "__main__":
    program = None
    with open(Path(__file__).parent / "in.txt", "r") as file:
        program = file.read().strip().split("\n")

    print(waypoints1(program))
    print(waypoints2(program))