# tracker/rekap_kelas.py

from .mahasiswa import Mahasiswa
from .penilaian import Penilaian

class RekapKelas:
    """Manajer untuk menyimpan dan mengelola data Mahasiswa dan Penilaian."""
    
    def __init__(self):
        """Inisialisasi penyimpanan data mahasiswa dan penilaian ({nim: {'mhs': obj, 'nilai': obj}})."""
        self.data_kelas = {} # dictionary sesuai persyaratan [cite: 41]

    def predikat(self, nilai_akhir):
        """Menentukan predikat (huruf A-E) dari Nilai Akhir."""
        if nilai_akhir >= 85: return 'A'
        elif nilai_akhir >= 75: return 'B'
        elif nilai_akhir >= 65: return 'C'
        elif nilai_akhir >= 50: return 'D'
        else: return 'E'

    def tambah_mahasiswa(self, nim, nama, hadir_persen=0.0):
        """Menambahkan objek Mahasiswa baru ke data kelas."""
        if nim in self.data_kelas:
            print(f"Error: Mahasiswa dengan NIM {nim} sudah ada.")
            return

        mhs_obj = Mahasiswa(nim, nama, hadir_persen)
        nilai_obj = Penilaian() # Inisialisasi Penilaian kosong
        
        self.data_kelas[nim] = {'mhs': mhs_obj, 'nilai': nilai_obj}
        print(f"Mahasiswa {nama} ({nim}) berhasil ditambahkan.")

    # ... Anda perlu menambahkan set_hadir() dan set_penilaian()
    
    def rekap(self):
        """Menghasilkan list of dict berisi rekap kinerja seluruh mahasiswa."""
        records = []
        for nim, data in self.data_kelas.items():
            nilai_akhir = data['nilai'].nilai_akhir()
            records.append({
                'NIM': nim,
                'Nama': data['mhs'].nama,
                'Hadir (%)': data['mhs'].hadir_persen,
                'Nilai Akhir': nilai_akhir,
                'Predikat': self.predikat(nilai_akhir)
            })
        return records