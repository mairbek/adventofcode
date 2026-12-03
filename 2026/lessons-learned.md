# Lessons learned

## Day 1

- **Use `Counter`.** `Counter(data)` replaces the `defaultdict(lambda: 0)` + loop for counting occurrences.
- **Break up long expressions into named variables.** Instead of one line doing `nlargest` + unpacking + `reduce`, name the intermediate step:

  ```python
  top = heapq.nlargest(3, [(count, n) for n, count in counts.items()])
  return prod(n for _, n in top)
  ```

  Descriptive names (`count`, `n`) also avoid reusing `k, v` with swapped meanings.
