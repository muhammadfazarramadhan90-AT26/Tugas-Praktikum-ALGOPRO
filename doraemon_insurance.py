class Policy:
    def __init__(self, nama: str, usia: int, uang_pertanggungan: float):
        self.nama = nama
        self.usia = usia
        self.uang_pertanggungan = uang_pertanggungan

    def hitung_premi(self) -> float:
        premi = 0.02 * self.uang_pertanggungan
        if self.usia > 50:
            premi *= 1.3  # Naik 30% jika usia > 50 tahun
        return premi


class Claim:
    def __init__(self, jumlah: float, keterangan: str = ""):
        self.jumlah = jumlah
        self.keterangan = keterangan

    def __add__(self, other):
        if isinstance(other, Claim):
            return Claim(self.jumlah + other.jumlah, "Total Klaim")
        if isinstance(other, (int, float)):
            return Claim(self.jumlah + other, "Total Klaim")
        return NotImplemented

    def __radd__(self, other):
        if other == 0:
            return Claim(self.jumlah, self.keterangan)
        return self.__add__(other)

    def __str__(self) -> str:
        return f"Claim(jumlah={self.jumlah:,.0f})"