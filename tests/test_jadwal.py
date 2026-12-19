from datetime import date

import pytest

from app.jadwal import Jadwal, jadwal_berikutnya


def test_membuat_jadwal_menormalkan_nama_hari():
    jadwal = Jadwal(rt="RT01", hari="Senin", kuota_kg=50)
    assert jadwal.hari == "senin"
    assert jadwal.sisa_kuota == 50


@pytest.mark.parametrize("hari,kuota", [("libur", 10), ("rabu", 0)])
def test_jadwal_tidak_valid_ditolak(hari, kuota):
    with pytest.raises(ValueError):
        Jadwal(rt="RT02", hari=hari, kuota_kg=kuota)


def test_tambah_setoran_mengurangi_sisa_kuota():
    jadwal = Jadwal(rt="RT03", hari="kamis", kuota_kg=20)
    assert jadwal.tambah_setoran(7.5) == 12.5


@pytest.mark.parametrize("berat,pesan", [(0, "lebih dari 0"), (25, "tidak mencukupi")])
def test_tambah_setoran_tidak_valid(berat, pesan):
    jadwal = Jadwal(rt="RT03", hari="kamis", kuota_kg=20)
    with pytest.raises(ValueError, match=pesan):
        jadwal.tambah_setoran(berat)


def test_jadwal_berikutnya_minggu_depan_jika_hari_sama():
    jumat = date(2026, 12, 18)
    assert jadwal_berikutnya("jumat", jumat) == date(2026, 12, 25)


def test_jadwal_berikutnya_hari_lain():
    jumat = date(2026, 12, 18)
    assert jadwal_berikutnya("Senin", jumat) == date(2026, 12, 21)
