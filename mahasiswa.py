# tracker/mahasiswa.py

class Mahasiswa:
    """Kelas yang merepresentasikan data dasar seorang mahasiswa."""
    
    def __init__(self, nim, nama, hadir_persen=0.0):
        """Inisialisasi objek Mahasiswa."""
        self.nim = nim
        self.nama = nama
        # Menggunakan underscore untuk enkapsulasi atribut
        self._hadir_persen = self._validasi_hadir(hadir_persen) 

    def _validasi_hadir(self, persen):
        """Helper untuk memastikan nilai 0 <= persen <= 100."""
        if not (0 <= persen <= 100):
            raise ValueError("Persentase kehadiran harus antara 0 dan 100.")
        return float(persen)

    @property
    def hadir_persen(self):
        """Properti untuk mendapatkan persentase kehadiran."""
        return self._hadir_persen

    @hadir_persen.setter
    def hadir_persen(self, value):
        """Setter dengan validasi untuk mengatur persentase kehadiran."""
        self._hadir_persen = self._validasi_hadir(value)

    def info(self):
        """Menampilkan profil singkat mahasiswa."""
        return f"[{self.nim}] {self.nama} (Hadir: {self.hadir_persen:.1f}%)"

# Catatan: Wajib ada properti (@property, @setter) untuk validasi[cite: 81].