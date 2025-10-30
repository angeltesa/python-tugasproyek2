# app.py (di root folder proyek)

import os
from tracker import RekapKelas, build_markdown_report, save_text

def run_cli():
    """Menjalankan interaksi Command Line Interface (CLI) program."""
    rekap_mgr = RekapKelas()
    
    # --- DATA DUMMY AWAL (Ana, Bimo, Cici, Dio) ---
    # Data ini dimuat secara otomatis saat program dijalankan agar ada data yang bisa dilihat dan diubah.

    # Ana (Nilai Akhir 89.65 / A)
    rekap_mgr.tambah_mahasiswa('230101001', 'Ana', 92.0)
    rekap_mgr.data_kelas['230101001']['nilai'].quiz = 90
    rekap_mgr.data_kelas['230101001']['nilai'].tugas = 90
    rekap_mgr.data_kelas['230101001']['nilai'].uts = 90
    rekap_mgr.data_kelas['230101001']['nilai'].uas = 89

    # Bimo (Nilai Akhir 63.25 / C)
    rekap_mgr.tambah_mahasiswa('230101002', 'Bimo', 60.0)
    rekap_mgr.data_kelas['230101002']['nilai'].quiz = 50
    rekap_mgr.data_kelas['230101002']['nilai'].tugas = 60
    rekap_mgr.data_kelas['230101002']['nilai'].uts = 65
    rekap_mgr.data_kelas['230101002']['nilai'].uas = 70

    # Cici (Nilai Akhir 94.25 / A)
    rekap_mgr.tambah_mahasiswa('230101003', 'Cici', 100.0)
    rekap_mgr.data_kelas['230101003']['nilai'].quiz = 100
    rekap_mgr.data_kelas['230101003']['nilai'].tugas = 95
    rekap_mgr.data_kelas['230101003']['nilai'].uts = 90
    rekap_mgr.data_kelas['230101003']['nilai'].uas = 95

    # Dio (Nilai Akhir 78.75 / B)
    rekap_mgr.tambah_mahasiswa('230101004', 'Dio', 70.0)
    rekap_mgr.data_kelas['230101004']['nilai'].quiz = 80
    rekap_mgr.data_kelas['230101004']['nilai'].tugas = 75
    rekap_mgr.data_kelas['230101004']['nilai'].uts = 80
    rekap_mgr.data_kelas['230101004']['nilai'].uas = 70

    print("Mahasiswa Ana, Bimo, Cici, Dio berhasil dimuat sebagai data contoh.")

    # Jika Anda ingin mengubah NIM/Nama mahasiswa yang sudah ada, silakan ubah di sini.
    # Contoh:
    # rekap_mgr.data_kelas['230101001']['mhs'].nama = 'Dian'
    
    while True:
        print("\n=== Student Performance Tracker")
        print("1) Muat data dari CSV (Belum diimplementasikan)")
        print("2) Tambah mahasiswa")
        print("3) Ubah presensi") 
        print("4) Ubah nilai")    
        print("5) Lihat rekap")
        print("6) Simpan laporan Markdown")
        print("7) Keluar")
        
        choice = input("Pilih menu: ")

        # --- MENU 2: TAMBAH MAHASISWA BARU ---
        if choice == '2':
            print("\n--- Tambah Mahasiswa Baru ---")
            nim = input("Masukkan NIM: ")
            nama = input("Masukkan Nama: ")
            
            # Panggil tambah_mahasiswa tanpa presensi, biarkan defaultnya 0.0
            rekap_mgr.tambah_mahasiswa(nim, nama) 
            print(f"Mahasiswa {nama} ({nim}) berhasil ditambahkan. Presensi dan Nilai diatur ke 0.0.")
            print("Gunakan Menu 3 dan 4 untuk mengisi datanya.")

        # --- MENU 3: UBAH PRESENSI ---
        elif choice == '3':
            nim = input("Masukkan NIM mahasiswa yang akan diubah presensi: ")
            if nim in rekap_mgr.data_kelas:
                try:
                    persen = float(input("Masukkan persentase kehadiran baru (0-100): "))
                    # set_hadir() dipanggil untuk memperbarui data
                    rekap_mgr.set_hadir(nim, persen)
                    print(f"Presensi NIM {nim} berhasil diperbarui.")
                except ValueError:
                    print("ERROR: Input persentase tidak valid. Harap masukkan angka.")
            else:
                print(f"ERROR: NIM {nim} tidak ditemukan.")

        # --- MENU 4: UBAH NILAI ---
        elif choice == '4':
            nim = input("Masukkan NIM mahasiswa: ")
            if nim in rekap_mgr.data_kelas:
                jenis = input("Jenis nilai yang akan diubah (quiz, tugas, uts, uas): ").lower()
                if jenis in ['quiz', 'tugas', 'uts', 'uas']:
                    try:
                        nilai = int(input(f"Masukkan nilai {jenis.upper()} (0-100): "))
                        # set_penilaian() dipanggil untuk memperbarui data
                        rekap_mgr.set_penilaian(nim, jenis, nilai)
                        print(f"Nilai {jenis.upper()} untuk NIM {nim} berhasil diperbarui.")
                    except ValueError:
                        print("ERROR: Input nilai tidak valid. Harap masukkan angka.")
                else:
                    print("ERROR: Jenis nilai tidak valid. Pilih antara quiz, tugas, uts, atau uas.")
            else:
                print(f"ERROR: NIM {nim} tidak ditemukan.")
        
        # --- MENU 5: LIHAT REKAP ---
        elif choice == '5':
            records = rekap_mgr.rekap()
            print("\n--- Rekap Data Mahasiswa ---")
            for r in records:
                # Menggunakan .get untuk penanganan key error yang lebih baik
                nama = r.get('Nama', 'N/A') 
                na = r.get('Nilai Akhir', 'N/A')
                predikat = r.get('Predikat', 'N/A')
                hadir = r.get('Hadir (%)', 'N/A')

                # Cek apakah nilai adalah angka sebelum format
                if isinstance(na, (int, float)):
                     na_str = f"{na:.2f}"
                else:
                    na_str = na
                
                if isinstance(hadir, (int, float)):
                    hadir_str = f"{hadir:.1f}%"
                else:
                    hadir_str = hadir

                print(f"NIM: {r['NIM']}, Nama: {nama}, NA: {na_str}, P: {predikat}, Hadir: {hadir_str}")
            print("----------------------------")

        # --- MENU 6: SIMPAN LAPORAN MARKDOWN ---
        elif choice == '6':
            # Pastikan folder out/ ada
            if not os.path.exists('out'):
                os.makedirs('out')
                
            records = rekap_mgr.rekap()
            markdown_content = build_markdown_report(records)
            save_text('out/REPORT.md', markdown_content) # Output wajib
            print("Laporan berhasil disimpan ke out/REPORT.md")
            
        # --- MENU 7: KELUAR ---
        elif choice == '7':
            print("Keluar dari program.")
            break
            
        else:
            print("Pilihan menu tidak valid. Silakan coba lagi.")


if __name__ == "__main__":
    # Pastikan app.py dapat dijalankan langsung
    run_cli()
