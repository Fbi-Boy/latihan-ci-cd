from app.laporan import jenis_terbanyak, ringkas_per_jenis

DATA = [
    {"jenis": "plastik", "berat_kg": 2},
    {"jenis": "kertas", "berat_kg": "1.5"},
    {"jenis": "plastik", "berat_kg": 3.5},
]


def test_ringkas_per_jenis_menjumlahkan_dan_mengurutkan():
    assert ringkas_per_jenis(DATA) == {"kertas": 1.5, "plastik": 5.5}


def test_jenis_terbanyak():
    assert jenis_terbanyak(DATA) == "plastik"


def test_jenis_terbanyak_data_kosong():
    assert jenis_terbanyak([]) is None
