import json


class Tabungan:
    def __init__(self):
        self._saldo = 0
        self._riwayat = []

    @property
    def saldo(self):
        return self._saldo
    @property
    def riwayat(self):
        return self._riwayat.copy()

    def setor(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah harus positif")
        self._saldo += jumlah
        self._riwayat.append(("setor", jumlah))

    def tarik(self, jumlah):
        if jumlah < 0:
            raise ValueError("Harus Positif")
        if self._saldo < jumlah:
            return False
        self._saldo -= jumlah
        self._riwayat.append(("tarik", jumlah))
        return True
    def simpan(self, nama_file):
        data = {"saldo": self._saldo, "riwayat": self._riwayat}
        with open(nama_file, "w", encoding='utf-8') as f:
            json.dump(data, f)
    def muat(self,nama_file):
        try:
            with open(nama_file, "r", encoding='utf-8') as f:
                data = json.load(f)

        except FileNotFoundError:
            return 
        self._saldo = data["saldo"]
        self._riwayat = [tuple(item) for item in data["riwayat"]]



