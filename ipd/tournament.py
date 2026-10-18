"""Matches and the round-robin tournament."""

PAYOFF = {
    ("C", "C"): (3, 3),
    ("C", "D"): (0, 5),
    ("D", "C"): (5, 0),
    ("D", "D"): (1, 1),
}


def play_match(a, b, rounds: int = 200, noise: float = 0.0) -> tuple[int, int]:
    raise NotImplementedError


def round_robin(strategies, rounds: int = 200, noise: float = 0.0) -> dict:
    raise NotImplementedError


if __name__ == "__main__":
    pass
