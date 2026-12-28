"""Strategies. 'C' = cooperate, 'D' = defect."""

import random


class Strategy:
    name = "Strategy"

    def move(self, mine: list[str], theirs: list[str]) -> str:
        """Given the move histories so far, return 'C' or 'D'."""
        raise NotImplementedError

    def __repr__(self):
        return self.name


class AlwaysCooperate(Strategy):
    name = "AlwaysCooperate"

    def move(self, mine, theirs):
        return "C"


class AlwaysDefect(Strategy):
    name = "AlwaysDefect"

    def move(self, mine, theirs):
        return "D"


class TitForTat(Strategy):
    name = "TitForTat"

    def move(self, mine, theirs):
        if not theirs:
            return "C"
        return theirs[-1]


class Grudger(Strategy):
    name = "Grudger"

    def move(self, mine, theirs):
        if "D" in theirs:
            return "D"
        else:
            return "C"


class Random(Strategy):
    name = "Random"

    def __init__(self, seed=None):
        self.rng = random.Random(seed)

    def move(self, mine, theirs):
        return self.rng.choice(["C", "D"])
