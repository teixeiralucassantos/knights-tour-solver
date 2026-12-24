"""A knight's tour solver - built from scratch - finds a sequence
of knight moves on an NxN chessboard that visits every square
exactly once, starting from a given square, using backtracking
ordered by Warnsdorff's heuristic so a full solution is usually
found almost immediately rather than after exploring huge dead
branches.

## Warnsdorff's heuristic: why visiting the most-constrained square first helps

At each step, among the knight's legal unvisited moves, Warnsdorff's
rule tries the one landing on the square with the *fewest* onward
moves first. The intuition is that a square with few remaining
exits is at greater risk of becoming permanently stranded (visited
too late to ever be reachable, or reachable but with nowhere left
to go from it) - visiting such squares earlier, while more options
are still open elsewhere on the board, avoids getting trapped with
isolated unvisited squares near the end of the tour. This is a
heuristic, not a guarantee, so the backtracking underneath still
retries other candidates if the greedy first choice leads to a dead
end - but in practice it makes full backtracking almost unnecessary
for most board sizes and starting squares.

## Why a full tour isn't always possible from every start

A knight's tour's existence depends on the board's color pattern (a
knight always moves between opposite-colored squares) and size -
some small boards, or certain starting squares on boards known to
have no solution from there, genuinely have none. The search
correctly returns `None` for those rather than looping forever,
since backtracking exhausts every ordering before giving up.
"""

from __future__ import annotations

__all__ = ["solve"]

_KNIGHT_MOVES = [(1, 2), (1, -2), (-1, 2), (-1, -2), (2, 1), (2, -1), (-2, 1), (-2, -1)]


def _legal_moves(n, position, visited):
    r, c = position
    moves = []
    for dr, dc in _KNIGHT_MOVES:
        nr, nc = r + dr, c + dc
        if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in visited:
            moves.append((nr, nc))
    return moves


def _onward_degree(n, position, visited):
    return len(_legal_moves(n, position, visited))


def solve(n, start=(0, 0)):
    """Returns a list of `n * n` `(row, col)` positions forming a
    full knight's tour on an `n`x`n` board starting at `start`, or
    `None` if no tour exists from there."""
    total_squares = n * n
    visited = {start}
    tour = [start]

    def backtrack(position):
        if len(tour) == total_squares:
            return True

        candidates = _legal_moves(n, position, visited)
        candidates.sort(key=lambda move: _onward_degree(n, move, visited))

        for move in candidates:
            visited.add(move)
            tour.append(move)

            if backtrack(move):
                return True

            tour.pop()
            visited.discard(move)

        return False

    if backtrack(start):
        return list(tour)
    return None
