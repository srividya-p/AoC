from pathlib import Path

from twenty_six.timer import timeit


@timeit
def forest1(fmap):
    squares = 0
    coords = set()

    for i in range(141):
        for j in range(141):
            if fmap[i][j] == '#':
                coords.add((i, j,))

    for coord in coords:
        ci, cj = coord
        d = min((141 - ci), (141 - cj))

        for dk in range(1, d):
            if (ci+dk, cj,) in coords and (ci, cj+dk,) in coords and (ci+dk, cj+dk,) in coords:
                squares += 1

    return squares


@timeit
def forest2(fmap):
    squares = 0
    coords = set()

    for i in range(141):
        for j in range(141):
            if fmap[i][j] == '#':
                coords.add((i, j,))

    for coord1 in coords:
        ci1, cj1 = coord1
        for coord2 in coords:
            if coord1 == coord2:
                continue
            
            ci2, cj2 = coord2

            dci, dcj = (ci2 - ci1), (cj2 - cj1)

            if (ci2 + dcj, cj2 - dci,) in coords and (ci1 + dcj, cj1 - dci,) in coords:
                squares += 1

    return squares // 4



if __name__ == "__main__":
    fmap = None
    with open(Path(__file__).parent / "in.txt", "r") as file:
        fmap = file.read().strip().split("\n")

    print(forest1(fmap))
    print(forest2(fmap))