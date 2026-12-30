"""Data contoh bersama untuk semua lampiran. Nama orang dan sekolah rekaan.

Rujukan: CP IPAS Fase B (Kepka BSKAP 046/H/KR/2025), alokasi waktu kelas III-IV
(Permendikdasmen 13/2025, Lampiran II Tabel 3), Panduan Pembelajaran dan Asesmen edisi revisi 2025.
"""
from pathlib import Path

KELUARAN = Path(__file__).resolve().parents[2] / 'public' / 'unduhan'
SEKOLAH, GURU, KEPALA, TAHUN = 'SD Contoh Nusantara', 'Nama Guru, S.Pd.', 'Nama Kepala Sekolah, M.Pd.', '2026/2027'
MURID = ['Adit Ramadhan', 'Bella Lestari', 'Citra Ayuningtyas', 'Dimas Saputra', 'Eka Wulandari', 'Fajar Nugroho', 'Gita Permata', 'Hadi Kurnia']
JK = 'LPPLPLPL'
JP_MINGGU = 5  # IPAS kelas III-IV: 180 JP per tahun dibagi 36 minggu
# (nomor, tujuan pembelajaran, JP). Tiap semester 18 minggu x 5 JP = 90 JP.
TP = {
    1: [
        ('4.1', 'Menjelaskan perubahan bentuk energi pada alat sehari-hari dari hasil pengamatan', 15),
        ('4.2', 'Menjelaskan manfaat perubahan bentuk energi bagi kehidupan sehari-hari', 10),
        ('4.3', 'Membedakan gaya otot, gesek, magnet, pegas, dan gravitasi melalui contoh kegiatan', 15),
        ('4.4', 'Menjelaskan pengaruh gaya terhadap arah, gerak, dan bentuk benda melalui percobaan', 15),
        ('4.5', 'Menjelaskan peran, tugas, dan interaksi sosial orang di sekitar rumah dan sekolah', 15),
        ('4.6', 'Menunjukkan letak kabupaten/kota dan provinsi tempat tinggal pada peta', 10),
        ('', 'Asesmen sumatif akhir semester dan cadangan', 10),
    ],
    2: [
        ('4.7', 'Mengklasifikasikan ragam bentang alam di daerahnya dari gambar atau peta', 15),
        ('4.8', 'Menjelaskan keterkaitan bentang alam dengan profesi masyarakat dan ragam budaya', 20),
        ('4.9', 'Menjelaskan upaya melestarikan budaya dan kearifan lokal di daerahnya', 15),
        ('4.10', 'Menjelaskan penyebab dan dampak perubahan iklim', 15),
        ('4.11', 'Menghasilkan solusi pelestarian sumber daya alam dari masalah nyata di sekitar', 15),
        ('', 'Asesmen sumatif akhir tahun dan cadangan', 10),
    ],
}
# (bulan, minggu dalam bulan, minggu yang tidak efektif, keterangan). Contoh; ikuti kalender dinas.
KALENDER = {
    1: [('Juli', 4, [1, 2], 'Libur akhir tahun ajaran dan penerimaan murid baru'), ('Agustus', 4, [], ''), ('September', 4, [], ''),
        ('Oktober', 4, [], ''), ('November', 4, [], ''), ('Desember', 4, [1, 2, 3, 4], 'Pengolahan nilai, pembagian rapor, dan libur semester')],
    2: [('Januari', 4, [1], 'Libur semester'), ('Februari', 4, [], ''), ('Maret', 4, [2, 3], 'Libur hari raya'), ('April', 4, [], ''),
        ('Mei', 4, [], ''), ('Juni', 4, [2, 3, 4], 'Pengolahan nilai, pembagian rapor, dan libur')],
}
for s in (1, 2):
    assert sum(t[2] for t in TP[s]) == 90 == JP_MINGGU * sum(b[1] - len(b[2]) for b in KALENDER[s])
