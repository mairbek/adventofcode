from collections import defaultdict
from functools import reduce
import operator

import heapq
import sys


def parse(lines):
    return [int(l) for l in lines]


def part1(data):
    counts = defaultdict(lambda : 0)

    for item in data:
        counts[item] += 1
    return reduce(operator.mul, [v for k, v in heapq.nlargest(3, [(v, k) for k, v in counts.items()])])



def part2(data):
    counts = defaultdict(lambda : 0)

    for item in data:
        counts[item] += 1
    return reduce(operator.mul, [v for _, v in heapq.nlargest(3, [(-v, k) for k, v in counts.items()])])


def main():
    lines = [line.rstrip("\n") for line in sys.stdin]
    data = parse(lines)

    print(f"Part 1 {part1(data)}")
    print(f"Part 2 {part2(data)}")


if __name__ == "__main__":
    main()
