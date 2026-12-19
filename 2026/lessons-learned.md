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

## Day 8

- **Don't build a huge string; trace a position back.** Each letter past the seed is a copy of an earlier one, so walk each password position back to the seed: find the step it was added in, then the position it was copied from.
- **Find the largest whole number under an increasing formula by rounding, not by searching.** To get the largest `root` with `root * (root - 1) / 2 <= t`, solve the quadratic exactly and round down:

  ```python
  root = (1 + math.isqrt(8 * t + 1)) // 2
  ```

  Counting down to the nearest triangular number took ~6s at 10^14; this is instant.
- **Check the formula against brute force on small inputs**, especially exact boundaries (the last letter of a step).

Puzzles to go through:

- [ ] 2016 day 9 (Explosives in Cyberspace) part 2: compute the length without building the string
- [ ] 2016 day 16 (Dragon Checksum): string that grows by reversed copies, like this one
- [ ] 2017 day 17 (Spinlock) part 2: track one position instead of the whole buffer
- [ ] 2019 day 22 (Slam Shuffle) part 2: trace one card's position back through a huge number of shuffles (hard)
- [ ] 2015 day 25 (Let It Snow): find an index in a diagonal ordering with triangular numbers
- [ ] 2017 day 3 (Spiral Memory) part 1: find a ring from a square root instead of walking the spiral
- [ ] 2021 day 17 (Trick Shot): triangular numbers bound the search
- [ ] 2023 day 6 (Wait For It): quadratic formula with rounding at exact boundaries
