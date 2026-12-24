# knights-tour-solver

A knight's tour solver - built entirely from scratch - finds a
sequence of knight moves on an NxN chessboard that visits every
square exactly once, using backtracking ordered by Warnsdorff's
heuristic so a full solution is usually found almost immediately.

## Decisions worth knowing

- **Warnsdorff's heuristic, not a guarantee**: at each step, among
  the knight's legal unvisited moves, the one landing on the square
  with the *fewest* onward moves is tried first - a square with few
  remaining exits risks becoming stranded, so visiting it earlier
  (while more options are open elsewhere) avoids getting trapped
  near the end of the tour. This is a heuristic ordering, not a
  proof, so backtracking still retries other candidates if the
  greedy first choice leads to a dead end - but in practice it makes
  full backtracking almost unnecessary even on a full 8x8 board.
- **Correctly reports no tour on boards where none exists**: a
  knight's tour's existence depends on board size and the knight's
  color-alternating movement; 3x3 and 4x4 boards genuinely have no
  tour from any starting square, a well-documented mathematical
  fact, and backtracking exhausts every ordering before correctly
  returning `None` rather than looping forever.

## Usage

```python
from knights_tour_solver import solve

solve(8, start=(0, 0))
# [(0, 0), (2, 1), (4, 2), ..., 64 squares total]
```

## Tests

`pytest` (5 tests, including the known-unsolvable 3x3/4x4 cases)
plus an end-to-end demo: a full 8x8 chessboard tour found instantly
from a corner and from a middle square, each validated against
independent knight-move adjacency checking.

- `test_3x3_and_4x4_have_no_knights_tour` is the strongest available
  correctness check for the unsolvable side - cross-checked against
  a well-documented mathematical fact about knight's tours, not
  just the solver's own say-so.

## Known limitations

- Finds an *open* tour (visiting every square once, ending anywhere)
  rather than a *closed* tour (one that also ends a legal knight
  move away from the start) - the two are related but distinct
  problems, and this solver only addresses the open case.
- Warnsdorff ordering can still occasionally need real backtracking
  on larger or more constrained boards - pathological cases exist
  where the heuristic alone would be slow without the backtracking
  fallback this solver always keeps active.
