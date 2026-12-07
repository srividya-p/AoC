from collections import defaultdict
from pathlib import Path

from twenty_six.timer import timeit


@timeit
def lights1(connections):
    adj_list = defaultdict(set)

    for conn in connections:
        node, neighbours = conn.split("-")
        neighbours = neighbours.split(",")
        adj_list[node].update(neighbours)
        for neighbour in neighbours:
            adj_list[neighbour].add(node)

    remaining = {k: set(v) for k, v in adj_list.items()}

    while len(remaining) > 1:
        outer_ring = [node for node, nbrs in remaining.items() if len(nbrs) <= 3]
        
        for node in outer_ring:
            for nbr in remaining[node]:
                remaining[nbr].discard(node)
            del remaining[node]

    center = next(iter(remaining))

    return center


@timeit
def lights2(connections):
    pass



if __name__ == "__main__":
    connections = None
    with open(Path(__file__).parent / "in.txt", "r") as file:
        connections = file.read().strip().split("\n")

    print(lights1(connections))
    print(lights2(connections))