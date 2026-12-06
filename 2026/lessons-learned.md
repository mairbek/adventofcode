# Lessons learned

## Day 1

- **Use `Counter`.** `Counter(data)` replaces the `defaultdict(lambda: 0)` + loop for counting occurrences.
- **Break up long expressions into named variables.** Instead of one line doing `nlargest` + unpacking + `reduce`, name the intermediate step:

  ```python
  top = heapq.nlargest(3, [(count, n) for n, count in counts.items()])
  return prod(n for _, n in top)
  ```

  Descriptive names (`count`, `n`) also avoid reusing `k, v` with swapped meanings.

## Day 5

- **BFS with unit-cost steps doesn't need a heap.** Expand one level at a time with sets: `frontier` holds the states first reached at the current depth, `seen` holds everything reached so far.

  ```python
  seen = {start}
  frontier = {start}
  for _ in range(max_steps):          # or `while frontier:` for full reachability
      nxt = set()
      for state in frontier:
          for move in moves:
              nxt.add(step(state, move))
      frontier = nxt - seen
      seen |= frontier
  ```

  The depth is the loop counter, so states don't carry it, and `nxt - seen` drops revisits in one go.
