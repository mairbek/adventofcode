import re
import sys

import z3


def parse(lines):
    """Return every instruction as (name, rule). Names can be defined more than once."""
    rules = []
    for line in lines:
        if not line:
            continue
        if m := re.fullmatch(r"([A-Z]+) is at ([-+]?\d+),([-+]?\d+)", line):
            rules.append((m[1], ("at", (int(m[2]), int(m[3])))))
        elif m := re.fullmatch(r"([A-Z]+) is ([-+]?\d+),([-+]?\d+) from ([A-Z]+)", line):
            rules.append((m[1], ("offset", (int(m[2]), int(m[3])), m[4])))
        elif m := re.fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
            rules.append((m[1], ("between", m[2], m[3])))
        else:
            raise ValueError(f"bad line: {line!r}")
    return rules


def eval_(instr, data):
    if isinstance(instr, str):
        return eval_(data[instr], data)
    if isinstance(instr, tuple) and isinstance(instr[0], int):
        return instr
    match instr[0]:
        case 'at':
            return eval_(instr[1], data)
        case 'offset':
            a, b = eval_(instr[1], data), eval_(instr[2], data)
            return (a[0] + b[0]), (a[1] + b[1])
        case 'between':
            a, b = eval_(instr[1], data), eval_(instr[2], data)
            return ((a[0] + b[0]) // 2), ((a[1] + b[1]) // 2)



def part1(rules):
    data = dict(rules)  # one definition per name is enough to follow SHOVEL's chain
    return eval_(data['SHOVEL'], data)


def part2(rules):
    # Some locations are only reachable by solving equations together (and some
    # names are never defined), so give every name an unknown position and add one
    # equation per instruction.
    pos = {}

    def var(name):
        if name not in pos:
            pos[name] = (z3.Real(f"{name}_x"), z3.Real(f"{name}_y"))
        return pos[name]

    solver = z3.Solver()
    for name, rule in rules:
        x, y = var(name)
        match rule:
            case ("at", (ax, ay)):
                solver.add(x == ax, y == ay)
            case ("offset", (dx, dy), ref):
                rx, ry = var(ref)
                solver.add(x == rx + dx, y == ry + dy)
            case ("between", a, b):
                (ax, ay), (bx, by) = var(a), var(b)
                solver.add(2 * x == ax + bx, 2 * y == ay + by)

    if "X" not in pos:
        return None  # e.g. the example, which has no X

    if solver.check() != z3.sat:
        raise ValueError("instructions are inconsistent")
    model = solver.model()
    tx, ty = var("X")
    vx, vy = model.eval(tx), model.eval(ty)

    # The equations must pin X down: no other position may satisfy them.
    solver.add(z3.Or(tx != vx, ty != vy))
    if solver.check() != z3.unsat:
        raise ValueError("X is not uniquely determined")

    return f"{vx.as_fraction()},{vy.as_fraction()}"


def main():
    lines = [line.rstrip("\n") for line in sys.stdin]
    data = parse(lines)

    print(f"Part 1 {part1(data)}")
    print(f"Part 2 {part2(data)}")


if __name__ == "__main__":
    main()
