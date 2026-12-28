from ipd.strategies import AlwaysCooperate
from ipd.tournament import play_match
from ipd.strategies import AlwaysDefect
from ipd.strategies import TitForTat
from ipd.strategies import Grudger
from ipd.strategies import Random


def test_defect_cooperate():
    assert play_match(AlwaysDefect(), AlwaysCooperate(), rounds=200) == (1000, 0)


def test_TitForTat_vs_AlwaysDefect():
    assert play_match(TitForTat(), AlwaysDefect(), rounds=200) == (199, 204)


def test_Grudger_TitforTat():
    assert play_match(Grudger(), TitForTat(), rounds=200) == (600, 600)


def test_random_TitForTat():
    result1 = play_match(Random(seed=1), TitForTat(), rounds=200)
    result2 = play_match(Random(seed=1), TitForTat(), rounds=200)
    assert result1 == result2
