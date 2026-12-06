from pathlib import Path

from twenty_six.timer import timeit


@timeit
def barcode1(barcodes):
    total = 0

    for b in barcodes:
        chars, cl = set(b), len(set(b))
        if cl <= 2 and '?' in chars:
            total += 1
        else:
            for p in range(1, len(b) + 1):
                if all(len(set(b[r::p]) - {'?'}) <= 1 for r in range(p)):
                    total += p
                    break

    return total


@timeit
def barcode2(barcodes):
    barcode = "".join(barcodes)
    total = barcode1([barcode])
    return total



if __name__ == "__main__":
    barcodes = None
    with open(Path(__file__).parent / "in.txt", "r") as file:
        barcodes = file.read().strip().split("\n")

    print(barcode1(barcodes))
    print(barcode2(barcodes))