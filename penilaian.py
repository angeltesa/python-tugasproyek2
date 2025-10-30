# tracker/penilaian.py

class Penilaian:
    """Kelas yang mengelola nilai-nilai akademik dan perhitungan nilai akhir."""
    
    # Bobot nilai sesuai tugas: Quiz(15%), Tugas(25%), UTS(25%), UAS(35%) [cite: 35]
    BOBOT = {'quiz': 0.15, 'tugas': 0.25, 'uts': 0.25, 'uas': 0.35}

    def __init__(self, quiz=0, tugas=0, uts=0, uas=0):
        """Inisialisasi objek Penilaian dengan nilai awal (default 0)."""
        # Gunakan atribut terenkapsulasi yang akan divalidasi oleh setter
        self.quiz = quiz
        self.tugas = tugas
        self.uts = uts
        self.uas = uas

    def _validasi_nilai(self, nilai):
        """Helper untuk memastikan nilai 0 <= nilai <= 100."""
        if not (0 <= nilai <= 100):
            raise ValueError("Nilai harus antara 0 dan 100.")
        return int(nilai)

    # --- Property dan Setter untuk Quiz ---
    @property
    def quiz(self): return self._quiz
    @quiz.setter
    def quiz(self, value): self._quiz = self._validasi_nilai(value)

    # --- Property dan Setter untuk Tugas ---
    @property
    def tugas(self): return self._tugas
    @tugas.setter
    def tugas(self, value): self._tugas = self._validasi_nilai(value)

    # --- Property dan Setter untuk UTS ---
    @property
    def uts(self): return self._uts
    @uts.setter
    def uts(self, value): self._uts = self._validasi_nilai(value)

    # --- Property dan Setter untuk UAS ---
    @property
    def uas(self): return self._uas
    @uas.setter
    def uas(self, value): self._uas = self._validasi_nilai(value)
    
    def nilai_akhir(self):
        """Menghitung nilai akhir berbobot."""
        na = (self.quiz * self.BOBOT['quiz'] +
              self.tugas * self.BOBOT['tugas'] +
              self.uts * self.BOBOT['uts'] +
              self.uas * self.BOBOT['uas'])
        return round(na, 2)