import math
import sys
from collections import defaultdict, deque


def parse(lines):
    graph = defaultdict(set)
    for line in lines:
        if not line:
            continue
        light, _, rest = line.partition("-")
        if not rest:
            raise ValueError(f"bad line: {line!r}")
        for other in rest.split(","):
            graph[light].add(other)
            graph[other].add(light)
    return dict(graph)


def part1(graph):
    vertices = {k: i for i, k in enumerate(sorted(graph.keys()))}
    dist = [[0 for _ in range(len(vertices))] for _ in range(len(vertices))]

    for vi in vertices:
        q = deque()
        q.append((vi, 0))
        visited = set()
        while q:
            v, d = q.popleft()
            if v in visited:
                continue
            visited.add(v)
            dist[vertices[vi]][vertices[v]] = d
            for n in graph[v]:
                q.append((n, d + 1))

    min_d = math.inf
    min_v = None
    for v in vertices:
        m = max(dist[vertices[v]])
        if m < min_d:
            min_d = m
            min_v = v
    return min_v


def diamond_iter(si, sj, d):
    for i in range(d + 1):
        j = d - i
        visited = set()
        for di, dj in [(1, 1), (-1, 1), (1, -1), (-1, -1)]:
            ri, rj = si + i * di, sj + j * dj
            if (ri, rj) in visited:
                continue
            visited.add((ri, rj))
            yield ri, rj


def locate(vertices, dist, known, v):
    result = None
    for vi, (xi, yi) in known.items():
        d = dist[vertices[v]][vertices[vi]]
        ring = set(diamond_iter(xi, yi, d))
        result = ring if result is None else result & ring
    if len(result) == 1:
        return next(iter(result))
    return None


def part2(graph):
    vertices = {k: i for i, k in enumerate(sorted(graph.keys()))}
    dist = [[0 for _ in range(len(vertices))] for _ in range(len(vertices))]

    for vi in vertices:
        q = deque()
        q.append((vi, 0))
        visited = set()
        while q:
            v, d = q.popleft()
            if v in visited:
                continue
            visited.add(v)
            dist[vertices[vi]][vertices[v]] = d
            for n in graph[v]:
                q.append((n, d + 1))
    known = {
        '1': (47, 30),
        '2': (29, 59),
        '3': (56, 35),
    }
    for v in vertices:
        result = locate(vertices, dist, known, v)
        if result is not None:
            known[v] = result
            result = locate(vertices, dist, known, '2026')
            if result is not None:
                return result
    return None


def main():
    lines = [line.rstrip("\n") for line in sys.stdin]
    data = parse(lines)

    print(f"Part 1 {part1(data)}")
    print(f"Part 2 {part2(data)}")


if __name__ == "__main__":
    main()
