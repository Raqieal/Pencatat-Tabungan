from app.tabungan import Tabungan
import pytest


def test_riwayat():
    t = Tabungan()
    t.setor(5000)
    t.tarik(1000)
    t.tarik(999999)
    assert t.riwayat == [("setor", 5000),("tarik", 1000)]

def test_riwayat_aman():
    t = Tabungan()
    t.riwayat.append("palsu")
    assert t.riwayat == []

def test_setor():
    t = Tabungan()
    t.setor(5000)
    assert t.saldo ==  5000

def test_tarik():
    t = Tabungan()
    t.setor(5000)
    assert t.tarik(1000) is True
    assert t.saldo == 4000

def test_tarik_neg():
    t = Tabungan()
    with pytest.raises(ValueError):
        t.tarik(-100)

def test_tarik_kurang():
    t = Tabungan()
    assert t.tarik(100) is False
    assert t.saldo == 0

def test_setor_negatif():
    t = Tabungan()
    with pytest.raises(ValueError):
        t.setor(-100)

def test_simpan_muat(tmp_path):
    file = tmp_path / "data.json"
    a = Tabungan()
    a.setor(5000)
    a.simpan(file)

    b = Tabungan()
    b.muat(file)
    assert b.saldo == 5000
    assert b.riwayat == [("setor", 5000)]

def test_muat_tanpa_file(tmp_path):
    t = Tabungan()
    t.muat(tmp_path / "tidak_ada.json")
    assert t.saldo == 0