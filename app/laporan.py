"""Ringkasan setoran untuk laporan bulanan."""

from collections import defaultdict
from typing import Iterable


def ringkas_per_jenis(setoran: Iterable[dict]) -> dict[str, float]:
    """Menjumlahkan berat setoran per jenis sampah."""
    hasil: dict[str, float] = defaultdict(float)
    for item in setoran:
        hasil[item["jenis"]] += float(item["berat_kg"])
    return dict(sorted(hasil.items()))


def jenis_terbanyak(setoran: Iterable[dict]) -> str | None:
    """Mengembalikan jenis sampah dengan total berat tertinggi."""
    ringkasan = ringkas_per_jenis(setoran)
    if not ringkasan:
        return None
    return max(ringkasan, key=lambda jenis: ringkasan[jenis])
