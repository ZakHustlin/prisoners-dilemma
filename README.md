# prisoners-dilemma

A recreation of Axelrod's iterated prisoner's dilemma tournament, followed by noise and evolutionary dynamics.

## Plan
1. **Engine:** payoff matrix (T=5, R=3, P=1, S=0), a `Strategy` base class with `move(mine, theirs)`, 200-round matches, round-robin tournament.
2. **Classic field:** AlwaysCooperate, AlwaysDefect, TitForTat, Grudger, Random. *Predict the winner before running it.*
3. **Noise:** each move misfires with probability p. Does Tit-for-Tat survive? Try Generous TFT and Pavlov.
4. **My strategy:** design one to beat the field and explain why it works.
5. **Evolution:** population share ∝ score over generations, plotted.

## Questions to answer in this README
- Why does "nice, retaliatory, forgiving, clear" win?
- What changes with noise, and why?
- Bounded rationality: Aaronson §11 on the finitely repeated dilemma.

## Run
```bash
python -m ipd.tournament
python -m pytest
```
