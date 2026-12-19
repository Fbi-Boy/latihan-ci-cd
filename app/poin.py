"""Perhitungan bonus poin warga berdasarkan level keanggotaan."""

PENGALI_LEVEL = {"gold": 2.0, "silver": 1.5}
BONUS_REGULER = 10
AMBANG_BONUS = 100


def hitung_bonus(poin: int, level: str) -> float:
    """Mengembalikan poin setelah bonus level diterapkan."""
    if level in PENGALI_LEVEL:
        return poin * PENGALI_LEVEL[level]
    return poin + BONUS_REGULER if poin > AMBANG_BONUS else poin
