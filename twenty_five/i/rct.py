from itertools import combinations
from pathlib import Path

from twenty_five.timer import timeit


@timeit
def movie_theatre1(red_tiles):
    max_area = 0
    for c1, c2 in combinations(red_tiles, 2):
        x1, y1 = c1
        x2, y2 = c2
        if x1 == x2 or y1 == y2:
            continue
        area = (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)
        max_area = max(area, max_area)

    return max_area



if __name__ == "__main__":
    red_tiles = None
    with open(Path(__file__).parent / "in.txt", "r") as file:
        input = file.read().strip().split("\n")
        red_tiles = [tuple(map(int, line.split(","))) for line in input]

    print(movie_theatre1(red_tiles))
