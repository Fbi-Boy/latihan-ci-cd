import pytest

from app.poin import hitung_bonus


@pytest.mark.parametrize(
    "poin,level,hasil",
    [(50, "gold", 100.0), (40, "silver", 60.0), (150, "reguler", 160), (80, "reguler", 80)],
)
def test_hitung_bonus(poin, level, hasil):
    assert hitung_bonus(poin, level) == hasil
