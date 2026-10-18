"""Strategies. 'C' = cooperate, 'D' = defect."""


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


# TODO: AlwaysDefect, TitForTat, Grudger, Random, ...
