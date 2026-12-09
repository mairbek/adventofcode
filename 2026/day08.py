import sys

def parse(lines):
    """Return (seed, password_start, password_length)."""
    if isinstance(lines, str):
        lines = lines.splitlines()

    values = [line.split(":", 1)[1].strip() for line in lines if line.strip()]
    seed, start, length = values
    return seed, int(start), int(length)

def part1(input):
    seed, start, lenght = input
    pswd = seed
    i = 0
    while len(pswd) < (start + lenght):
        pswd += pswd[i:2*i+1][::-1]
        i += 1
    return pswd[start-1:start+lenght-1]


def part2(input):
    seed, start, lenght = input
    pswd = seed
    i = 0
    while i < 100000000000000:
        pswd[i:2*i+1][::-1]
        i += 1
    # return (pswd, i)


def main():
    lines = [line.rstrip("\n") for line in sys.stdin]
    data = parse(lines)

    print(f"Part 1 {part1(data)}")
    print(f"Part 2 {part2(data)}")


if __name__ == "__main__":
    main()
