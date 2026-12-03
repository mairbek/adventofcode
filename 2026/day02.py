from collections import Counter
import sys

COLORS = "roygbv"



def parse(lines):
    if len(lines) > 1:
        raise ValueError("expect single line")
    return [COLORS.index(i) for i in lines[0]]


def dist(i, j):
    n = len(COLORS)
    d = j - i
    if d > 0:
        return d
    return d + n

def part1(data):
    result = 0
    pos = 0
    for v in data:
        result += dist(pos, v)
        pos = v
    return result


def part2(data):
    result = 0
    q = Counter(data)
    pos = 0
    for _ in data:
        max_v = -1
        max_d = 0
        for v in q:
            d = dist(pos, v)
            if d > max_d:
                max_v = v
                max_d = d
        pos = max_v
        result += max_d
        q[pos] -= 1
        if q[pos] == 0:
            del q[pos]
    return result


def main():
    lines = [line.rstrip("\n") for line in sys.stdin]
    data = parse(lines)

    print(f"Part 1 {part1(data)}")
    print(f"Part 2 {part2(data)}")


if __name__ == "__main__":
    main()
