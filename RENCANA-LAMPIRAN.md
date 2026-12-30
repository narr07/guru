# Rencana Lampiran dan Perbaikan Isi guru.permadi.dev

Tujuan: setiap halaman yang membahas dokumen memiliki contoh terisi dan format kosong yang bisa diunduh, dan isinya merujuk sumber resmi.

## Aturan

1. **Urutan sumber:** `sumber/` di repo ini dan proyek Guru Kampung lebih dulu. Internet hanya untuk mengisi kekurangan, dan hanya dari situs resmi pemerintah.
2. **Gratis dan berbayar:** situs ini memberi format kosong dan satu contoh terisi. Paket lengkap tetap dijual di Guru Kampung. Jangan menyalin isi paket berbayar.
3. **Satu benang contoh:** IPAS kelas IV, 5 JP per minggu, SD Contoh Nusantara. Data bersama ada di `scripts/lampiran/data.py`.
4. **Data rekaan:** jangan memakai nama murid, guru, atau sekolah asli.
5. **Angka kesepakatan** (bobot nilai, batas ketercapaian, pembagian JP) selalu disebut sebagai contoh.
6. Folder `sumber/` tidak ikut di-commit.

## Membuat ulang berkas

```sh
python scripts/lampiran/excel.py
python scripts/lampiran/word.py
python scripts/lampiran/word_asesmen.py
python scripts/lampiran/word_profesi.py
python scripts/lampiran/word_strategi.py
python scripts/lampiran/word_lkpd.py
python scripts/lampiran/word_umum.py
python scripts/lampiran/excel_profesi.py
pwsh scripts/lampiran/hitung.ps1 <path lengkap public/unduhan> <folder pdf>    # wajib: menyimpan hasil rumus Excel
pwsh scripts/lampiran/pdf-word.ps1 <path lengkap public/unduhan> <folder pdf>  # pratinjau Word
python scripts/lampiran/cek.py                                                 # semua tautan ada berkasnya
```

Perlu Python (openpyxl, python-docx) dan Microsoft Office. Lihat setiap PDF sebelum menerbitkan.

## Tahap

| Tahap | Isi | Status |
| :--- | :--- | :--- |
| 1 | 12 dokumen administrasi (18 berkas), halaman Kumpulan Template, tautan di 13 halaman administrasi | Tayang 30 Desember 2026 |
| 2 | Kurikulum: kisi-kisi dan soal, KKTP, observasi, asesmen awal dan pemetaan, rencana kokurikuler setahun, refleksi kokurikuler (12 berkas); urutan menu administrasi | Tayang 30 Desember 2026 |
| 3 | Pengembangan profesional: rencana dan laporan PTK, portofolio, berkas KKG, penghitung angka kredit (9 berkas); isi disesuaikan dengan aturan 2025-2026 | Tayang 30 Desember 2026 |
| 4 | Strategi: kesepakatan kelas, Program Pembelajaran Individual, jurnal literasi, langkah model pembelajaran (8 berkas) | Tayang 31 Desember 2026 |
| 5 | Materi per mata pelajaran: ringkasan CP dan TP per kelas, satu LKPD per mata pelajaran dengan kuncinya (18 berkas) | Tayang 31 Desember 2026 |
| 6 | Teknologi, soft skills, dan referensi: tautan resmi baru, surat orang tua, persetujuan foto, catatan pertemuan, daftar periksa, naskah video, rencana mingguan (12 berkas) | Tayang 31 Desember 2026 |

