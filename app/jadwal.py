"""Pengelolaan jadwal penjemputan sampah per RT."""

from dataclasses import dataclass, field
from datetime import date, timedelta

HARI = ["senin", "selasa", "rabu", "kamis", "jumat", "sabtu", "minggu"]


@dataclass
class Jadwal:
    """Jadwal penjemputan rutin satu RT."""

    rt: str
    hari: str
    kuota_kg: float
    terisi_kg: float = field(default=0.0)

    def __post_init__(self) -> None:
        if self.hari.lower() not in HARI:
            raise ValueError(f"Hari tidak valid: {self.hari}")
        if self.kuota_kg <= 0:
            raise ValueError("Kuota harus lebih dari 0")
        self.hari = self.hari.lower()

    @property
    def sisa_kuota(self) -> float:
        return round(self.kuota_kg - self.terisi_kg, 2)

    def tambah_setoran(self, berat_kg: float) -> float:
        """Mencatat setoran dan mengembalikan sisa kuota."""
        if berat_kg <= 0:
            raise ValueError("Berat setoran harus lebih dari 0")
        if berat_kg > self.sisa_kuota:
            raise ValueError("Kuota penjemputan tidak mencukupi")
        self.terisi_kg += berat_kg
        return self.sisa_kuota


def jadwal_berikutnya(hari: str, dari: date) -> date:
    """Mengembalikan tanggal terdekat (tidak termasuk hari ini) untuk hari tertentu."""
    target = HARI.index(hari.lower())
    selisih = (target - dari.weekday()) % 7 or 7
    return dari + timedelta(days=selisih)
