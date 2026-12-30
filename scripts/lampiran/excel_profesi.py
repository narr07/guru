"""Penghitung angka kredit guru PNS (Permendikdasmen 28/2026, Lampiran II). Jalankan: python scripts/lampiran/excel_profesi.py"""
from openpyxl.worksheet.datavalidation import DataValidation

from excel import MUDA, TENGAH, buku, isi, kepala, lembar, masukan, simpan

JENJANG = [('Ahli Pertama', 12.5, 50, 100), ('Ahli Muda', 25, 100, 200), ('Ahli Madya', 37.5, 150, 450), ('Ahli Utama', 50, 200, None)]
PREDIKAT = [('Sangat Baik', 1.5), ('Baik', 1), ('Butuh Perbaikan', .75), ('Kurang', .5), ('Sangat Kurang', .25)]

wb = buku('Penghitung Angka Kredit Guru PNS', [
    'Pilih jenjang jabatan Anda dan isi angka kredit yang sudah terkumpul sejak Anda masuk jenjang itu (lihat PAK terakhir).',
    'Bila di jenjang yang sama Anda sudah pernah naik pangkat, tulis angka kredit yang dipakai saat itu. Bila belum, tulis 0.',
    'Isi satu baris untuk setiap periode penilaian: tahun, jumlah bulan yang dinilai, dan predikat kinerjanya.',
    'Baca hasilnya di bagian bawah. Pakai hanya periode dalam jenjang jabatan yang sama; mulai lembar baru bila jenjang berubah.',
    'Hasil ini perkiraan untuk membantu Anda merencanakan. Angka resmi ditetapkan oleh Pejabat Penilai Kinerja dalam PAK.'],
    'Permendikdasmen Nomor 28 Tahun 2026, Pasal 44 dan Lampiran II.')
ws = lembar(wb, 'Tabel', 'TABEL KOEFISIEN DAN KEBUTUHAN ANGKA KREDIT', [20, 18, 18, 18], mendatar=False)
kepala(ws, 3, ['Jenjang', 'Koefisien per tahun', 'Kenaikan pangkat', 'Kenaikan jenjang'])
for i, b in enumerate(JENJANG):
    for c, v in enumerate(b, 1):
        isi(ws, 4 + i, c, '-' if v is None else v, rata=TENGAH)
kepala(ws, 10, ['Predikat', 'Persentase'])
for i, (p, n) in enumerate(PREDIKAT):
    isi(ws, 11 + i, 1, p, rata=TENGAH)
    isi(ws, 11 + i, 2, n, rata=TENGAH, fmt='0%')
isi(ws, 17, 1, 'Sumber: Permendikdasmen Nomor 28 Tahun 2026, Lampiran II.', kotak=False)

for nama, jenjang, awal, data in (('Contoh', 'Ahli Pertama', 25, [(2024, 12, 'Baik'), (2025, 12, 'Sangat Baik'), (2026, 6, 'Baik')]), ('Kosong', None, None, [])):
    ws = lembar(wb, nama, 'PENGHITUNG ANGKA KREDIT GURU', [26, 18, 24, 20], mendatar=False)
    for r, k, v in ((3, 'Jenjang jabatan', jenjang), (4, 'Angka kredit di jenjang ini', awal), (5, 'Sudah dipakai naik pangkat', None if awal is None else 0)):
        isi(ws, r, 1, k, tebal=True, fill=MUDA)
        masukan(ws, r, 2, v, TENGAH)
    kepala(ws, 6, ['Tahun', 'Bulan dinilai', 'Predikat kinerja', 'Angka kredit'])
    for i in range(10):
        r = 7 + i
        for c, v in enumerate(data[i] if i < len(data) else (None,) * 3, 1):
            masukan(ws, r, c, v, TENGAH)
        isi(ws, r, 4, f'=IF(OR($B$3="",B{r}="",C{r}=""),"",ROUND(VLOOKUP($B$3,Tabel!$A$4:$D$7,2,FALSE)*VLOOKUP(C{r},Tabel!$A$11:$B$15,2,FALSE)*B{r}/12,2))', rata=TENGAH, fmt='0.00')
    hasil = [('Jumlah angka kredit', '=IF(B3="","",N(B4)+SUM(D7:D16))'),
             ('Syarat kenaikan pangkat', '=IF(B3="","",VLOOKUP(B3,Tabel!A4:D7,3,FALSE))'),
             ('Kekurangan untuk pangkat', '=IF(B3="","",MAX(0,B19-(B18-N(B5))))'),
             ('Syarat kenaikan jenjang', '=IF(B3="","",VLOOKUP(B3,Tabel!A4:D7,4,FALSE))'),
             ('Kekurangan untuk jenjang', '=IF(OR(B3="",B21="-"),"",MAX(0,B21-B18))'),
             ('Tahun lagi untuk pangkat', '=IF(B3="","",ROUND(B20/VLOOKUP(B3,Tabel!A4:D7,2,FALSE),1))')]
    for i, (k, f) in enumerate(hasil):
        isi(ws, 18 + i, 1, k, tebal=True, fill=MUDA)
        isi(ws, 18 + i, 2, f, tebal=True, rata=TENGAH, fmt='0.00' if i < 5 else '0.0')
    isi(ws, 23, 3, 'Bila predikat setiap tahun "Baik"', kotak=False)
    isi(ws, 25, 1, 'Kenaikan jenjang juga memerlukan sertifikat pendidik, lulus Uji Kompetensi, dan lowongan jabatan.', kotak=False)
    ws.merge_cells('A25:D25')
    ws.row_dimensions[25].height = 30
    for f, sel in (("=Tabel!$A$4:$A$7", 'B3'), ("=Tabel!$A$11:$A$15", 'C7:C16')):
        dv = DataValidation(type='list', formula1=f, allow_blank=True)
        ws.add_data_validation(dv)
        dv.add(sel)
    dv = DataValidation(type='whole', operator='between', formula1='1', formula2='12', allow_blank=True, showErrorMessage=True, error='Isi 1 sampai 12 bulan.')
    ws.add_data_validation(dv)
    dv.add('B7:B16')
wb.move_sheet('Tabel', 2)
simpan(wb, 'penghitung-angka-kredit-guru')
print('selesai')
