import sys


def parse(lines):
    grid = [line for line in lines if line]
    width = len(grid[0])
    for row in grid:
        if len(row) != width:
            raise ValueError(f"ragged row: {row!r}")
        if set(row) - set("#."):
            raise ValueError(f"unexpected char in row: {row!r}")
    return grid


def part1(data):
    n = len(data)
    m = len(data[0])
    result = 0
    for i in range(n):
        for j in range(m):
            if data[i][j] != '#':
                continue
            for k in range(1, min(i,j) + 1):
                if data[i-k][j] == '#' and data[i][j-k] == '#' and data[i-k][j-k]=='#':
                    result += 1
    return result

def part2(data):
    n = len(data)
    m = len(data[0])
    result = 0
    for i in range(n):
        for j in range(m):
            for k in range(1, min(i,j) + 1):
                for r in range(k):
                    if data[i][j-r] == '#' and data[i-k+r][j] == '#' and data[i-r][j-k] == '#' and data[i-k][j-k + r]=='#':
                        result += 1
    return result


def main():
    lines = [line.rstrip("\n") for line in sys.stdin]
    data = parse(lines)

    print(f"Part 1 {part1(data)}")
    print(f"Part 2 {part2(data)}")


if __name__ == "__main__":
    main()
