from knights_tour_solver import solve


def _is_knight_move(a, b):
    dr, dc = abs(a[0] - b[0]), abs(a[1] - b[1])
    return (dr, dc) in [(1, 2), (2, 1)]


def _validate_tour(tour, n):
    if tour is None or len(tour) != n * n or len(set(tour)) != n * n:
        return False
    if set(tour) != {(r, c) for r in range(n) for c in range(n)}:
        return False
    return all(_is_knight_move(tour[i], tour[i + 1]) for i in range(len(tour) - 1))


class TestValidTours:
    def test_a_5x5_tour_from_the_corner_visits_every_square_by_legal_moves(self):
        tour = solve(5, (0, 0))
        assert _validate_tour(tour, 5)

    def test_a_6x6_tour_from_the_corner_visits_every_square_by_legal_moves(self):
        tour = solve(6, (0, 0))
        assert _validate_tour(tour, 6)

    def test_a_5x5_tour_from_the_center_visits_every_square_by_legal_moves(self):
        tour = solve(5, (2, 2))
        assert _validate_tour(tour, 5)

    def test_a_1x1_board_is_trivially_solved(self):
        assert solve(1, (0, 0)) == [(0, 0)]


class TestKnownUnsolvableBoards:
    def test_3x3_and_4x4_have_no_knights_tour(self):
        """A well-documented mathematical fact: no full knight's
        tour exists on a 3x3 or 4x4 board from any starting
        square."""
        assert solve(3, (0, 0)) is None
        assert solve(4, (0, 0)) is None
