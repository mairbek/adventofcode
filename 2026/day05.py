import re
import sys
import heapq


def parse(lines):
    buttons = []
    for label in re.findall(r"\[([^\]]+)\]", " ".join(lines)):
        if label == "oct":
            buttons.append(("oct", None))
        elif label == "bksp":
            buttons.append(("bksp", None))
        elif m := re.fullmatch(r"\*(\d+)", label):
            buttons.append(("mul", int(m[1])))
        elif m := re.fullmatch(r"/(\d+)", label):
            buttons.append(("div", int(m[1])))
        elif m := re.fullmatch(r"(\d+)->(\d+)", label):
            buttons.append(("replace", (m[1], m[2])))
        elif re.fullmatch(r"\d+", label):
            buttons.append(("append", label))
        else:
            raise ValueError(f"unknown button: [{label}]")
    return buttons


def part1(data):
    visited = set()
    q = []
    heapq.heappush(q, (0, '0'))
    while(q):
        depth, current = heapq.heappop(q)
        if depth > 3:
            continue
        if current in visited:
            continue
        visited.add(current)
        for op, val in data:
            new_val = None
            match op:
                case 'append':
                    if current == '0':
                        new_val = val
                    else:
                        new_val = current + val
                case 'mul':
                    new_val = str(int(current) * int(val))
                case 'div':
                    new_val = str(int(current) // int(val))
                case 'replace':
                    new_val = current.replace(val[0], val[1])
                case 'oct':
                    new_val = oct(int(current))[2:]
                case 'bksp':
                    new_val = current[:-1] or '0'
            if new_val is not None:
                new_val = str(int(new_val))
                heapq.heappush(q, (depth + 1, new_val))
    return sum([int(v) for v in visited])


def part2(data):
    visited = set()
    q = []
    heapq.heappush(q, (0, '0'))
    while(q):
        depth, current = heapq.heappop(q)
        if len(current) > 4:
            continue
        if current in visited:
            continue
        visited.add(current)
        for op, val in data:
            new_val = None
            match op:
                case 'append':
                    if current == '0':
                        new_val = val
                    else:
                        new_val = current + val
                case 'mul':
                    new_val = str(int(current) * int(val))
                case 'div':
                    new_val = str(int(current) // int(val))
                case 'replace':
                    new_val = current.replace(val[0], val[1])
                case 'oct':
                    new_val = oct(int(current))[2:]
                case 'bksp':
                    new_val = current[:-1] or '0'
            if new_val is not None:
                new_val = str(int(new_val))
                heapq.heappush(q, (depth + 1, new_val))
    return sum([int(v) for v in visited])


def main():
    lines = [line.rstrip("\n") for line in sys.stdin]
    data = parse(lines)

    print(f"Part 1 {part1(data)}")
    print(f"Part 2 {part2(data)}")


if __name__ == "__main__":
    main()
