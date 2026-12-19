import math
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
        pswd += pswd[i : 2 * i + 1][::-1]
        i += 1
    return pswd[start - 1 : start + lenght - 1]


def solve_quadratic(a, b, c):
    if a == 0:
        return []

    discriminant = (b * b) - (4 * a * c)

    # No real solutions if discriminant is negative
    if discriminant < 0:
        return []

    # Check if the discriminant is a perfect square
    sqrt_d = math.isqrt(discriminant)
    if sqrt_d * sqrt_d != discriminant:
        return []

    roots = []
    # Check both -b - sqrt(d) and -b + sqrt(d) for exact divisibility by 2a
    for numerator in (-b - sqrt_d, -b + sqrt_d):
        if numerator % (2 * a) == 0:
            roots.append(numerator // (2 * a))

    # Remove duplicate if discriminant == 0
    return sorted(set(roots))


def solve(t):
    i = t
    if i == 0:
        return 0, 1, 0
    while i > 0:
        roots = solve_quadratic(1, -1, -2 * i)
        if roots:
            root = max(roots)
            if root > 0:
                return i, root, t - i
        i -= 1
    return None


def backfill(seed, x):
    if x < len(seed):
        return seed[x]
    t = x - len(seed)
    r = solve(t)
    if not r:
        raise ValueError(f"wtf  {t} {x}")
    closest_t, n, offset = r
    rec = n - 1 + n - offset - 1
    return backfill(seed, rec)


def part2(input):
    seed, start, lenght = input
    start += 100000000000000
    result = []
    for i in range(start - 1, start - 1 + lenght):
        result.append(backfill(seed, i))
    return "".join(result)


def main():
    lines = [line.rstrip("\n") for line in sys.stdin]
    data = parse(lines)

    print(f"Part 1 {part1(data)}")
    print(f"Part 2 {part2(data)}")


if __name__ == "__main__":
    main()
