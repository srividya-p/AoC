from collections import Counter
from pathlib import Path

from twenty_six.timer import timeit


@timeit
def repeated_ids1(ids):
    frequency = Counter(ids).most_common()
    
    first, second, third = frequency[0][0], frequency[1][0], frequency[2][0]

    first, second, third = int(first), int(second), int(third)

    return first * second * third



@timeit
def repeated_ids2(ids):
    frequency = Counter(ids).most_common()
    
    first, second, third = frequency[-1][0], frequency[-2][0], frequency[-3][0]

    first, second, third = int(first), int(second), int(third)

    return first * second * third


if __name__ == "__main__":
    ids = None
    with open(Path(__file__).parent / "in.txt", "r") as file:
        ids = file.read().strip().split("\n")

    print(repeated_ids1(ids))
    print(repeated_ids2(ids))