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

## Day 6

Struggled:

- Couldn't come up with the optimal solution.
- Struggled with building the diamond and with orientation.
- Didn't think of using corners.

Practice:

- **BFS distances**: record the distance on first visit only.
- **Rebuild a structure from its connections**: start from distinguishable pieces (corners = degree 2), propagate forced moves, then try all 8 orientations.
- **Manhattan distance is ambiguous**: diamonds overlap, so 3 anchors don't always pin a point.
- **Generate, then filter**: candidates from one constraint, check the rest.
- **Check the idea by hand on the small example before coding.**

Puzzles to go through:

- [ ] 2026 day 6: re-solve from scratch with the corner + walk + 8 orientations method
- [ ] 2020 day 20 (Jurassic Jigsaw): assemble a grid from pieces, fix orientation
- [ ] 2021 day 19 (Beacon Scanner): find orientation + offset that align point sets
- [ ] 2022 day 22 (Monkey Map) part 2: recover a cube from how its faces connect

## Day 7

- **Check for duplicate keys before parsing into a dict.** 192 names were defined more than once; a `{name: rule}` dict silently kept only the last definition and dropped the lines that pinned X down. When in doubt, parse into a list of `(name, rule)`.
- **Equations that depend on each other in loops need a solver, not propagation.** Template for linear systems with z3:

  ```python
  pos = {}
  def var(name):
      if name not in pos:
          pos[name] = (z3.Real(f"{name}_x"), z3.Real(f"{name}_y"))
      return pos[name]

  solver = z3.Solver()
  # one solver.add(...) per input line
  solver.check()
  model = solver.model()
  value = model.eval(var("X")[0])

  # uniqueness check: no other value may satisfy the constraints
  solver.add(var("X")[0] != value)
  assert solver.check() == z3.unsat
  ```

  Use `Real`, not `Int`, when values can be fractional (midpoints).
