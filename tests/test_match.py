from ipd.strategies import AlwaysCooperate
from ipd.tournament import play_match


def test_mutual_cooperation():
    assert play_match(AlwaysCooperate(), AlwaysCooperate(), rounds=10) == (30, 30)
