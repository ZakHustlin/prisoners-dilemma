"""Matches and the round-robin tournament."""

PAYOFF = {
    ("C", "C"): (3, 3),
    ("C", "D"): (0, 5),
    ("D", "C"): (5, 0),
    ("D", "D"): (1, 1),
}


def play_match(a, b, rounds: int = 200, noise: float = 0.0) -> tuple[int, int]:
    a_total = 0
    b_total = 0
    a_history = []
    b_history = []
    for _ in range(rounds):
        a_move = a.move(a_history, b_history)
        b_move = b.move(b_history, a_history)

        
        a_score, b_score = PAYOFF[(a_move, b_move)]
        a_total += a_score
        b_total += b_score

        a_history.append(a_move)
        b_history.append(b_move)

    return (a_total, b_total)


def round_robin(strategies, rounds: int = 200, noise: float = 0.0, self_play: bool = True) -> dict:
    scores = {s.name: 0 for s in strategies}
    for i in range(len(strategies)):
        for j in range(i + 1, len(strategies)):
            a = strategies[i]
            b = strategies[j]
            a_score, b_score = play_match(a, b, rounds=rounds, noise=noise)
            scores[a.name] += a_score
            scores[b.name] += b_score
    if self_play:
        for s in strategies:
            s_score, s1_score = play_match(s, s, rounds=rounds, noise=noise)
            scores[s.name] += s_score
    return scores



if __name__ == "__main__":
    from ipd.strategies import AlwaysCooperate, AlwaysDefect, TitForTat, Grudger, Random

    for self_play in (True, False):
        field = [AlwaysCooperate(), AlwaysDefect(), TitForTat(), Grudger(), Random(seed=1)]
        scores = round_robin(field, self_play=self_play)
        print("self-play:", self_play)
        for name, total in sorted(scores.items(), key=lambda item: item[1], reverse=True):
            print(f"  {name:16} {total}")
        wins = {}
    for seed in range(1000):
        field = [AlwaysCooperate(), AlwaysDefect(), TitForTat(), Grudger(), Random(seed=seed)]
        scores = round_robin(field, self_play=False)
        winner = max(scores, key=scores.get)
        wins[winner] = wins.get(winner, 0) + 1
    print(wins)
    