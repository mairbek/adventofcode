import sys

COLORS = "roygbv"


def parse(lines):
    barcodes = [line for line in lines if line]
    for barcode in barcodes:
        if set(barcode) - set(COLORS + "?"):
            raise ValueError(f"unexpected char in barcode: {barcode!r}")
    return barcodes

def compare(a, b):
    result = []
    for i in range(len(a)):
        if a[i] == '?' and b[i] != '?':
            result.append(b[i])
        elif b[i] == '?' or a[i] == b[i]:
            result.append(a[i])
        else:
            return False
    return "".join(result)


def patterns(line):
    for k in range(1, len(line)):
        offset = 0
        found = True
        a, b = line[offset:offset+k],  line[offset+k:offset+2*k]
        while offset < len(line):
            if len(a) != len(b):
                a = a[:len(b)]
            if not a and not b:
                break
            c = compare(a, b)
            if not c:
                found = False
                break
            offset += k
            a = c
            b = line[offset+k:offset+2*k]
        if found:
            return k
    return len(line)

def part1(data):
    # TODO
    print(data)
    result = 0
    for d in data:
        result += patterns(d)
    # patterns(data[2])
    return result


def part2(data):
    # TODO
    data = "".join(data)
    return patterns(data)


def main():
    lines = [line.rstrip("\n") for line in sys.stdin]
    data = parse(lines)

    print(f"Part 1 {part1(data)}")
    print(f"Part 2 {part2(data)}")


if __name__ == "__main__":
    main()
