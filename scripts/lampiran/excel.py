"""Buat lampiran Excel. Jalankan: python scripts/lampiran/excel.py"""
from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation

from data import GURU, JK, JP_MINGGU, KALENDER, KELUARAN, KEPALA, MURID, SEKOLAH, TAHUN, TP

HIJAU, MUDA, KUNING, ABU = (PatternFill('solid', fgColor=c) for c in ('166534', 'DCFCE7', 'FEF9C3', 'D4D4D4'))
G = Side(style='thin', color='A3A3A3')
KOTAK = Border(left=G, right=G, top=G, bottom=G)
TENGAH = Alignment(horizontal='center', vertical='center', wrap_text=True)
KIRI = Alignment(vertical='center', wrap_text=True)


def isi(ws, r, c, v=None, *, tebal=False, fill=None, rata=KIRI, warna='000000', kotak=True, fmt=None, ukuran=10):
    s = ws.cell(r, c, v)
    s.font, s.alignment = Font('Arial', size=ukuran, bold=tebal, color=warna), rata
    if fill:
        s.fill = fill
    if kotak:
        s.border = KOTAK
    if fmt:
        s.number_format = fmt
    return s


def kepala(ws, r, judul, c0=1):
    for i, j in enumerate(judul):
        isi(ws, r, c0 + i, j, tebal=True, fill=HIJAU, rata=TENGAH, warna='FFFFFF')


def masukan(ws, r, c, v=None, rata=KIRI, fmt=None):
    return isi(ws, r, c, v, fill=KUNING, rata=rata, warna='0000FF', fmt=fmt)


def lembar(wb, nama, judul, lebar, identitas=(), mendatar=True, kosong=False):
    ws = wb.create_sheet(nama)
    ws.sheet_view.showGridLines = False
    for i, w in enumerate(lebar, 1):
        ws.column_dimensions[L(i)].width = w
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(lebar))
    isi(ws, 1, 1, judul, tebal=True, rata=TENGAH, kotak=False, ukuran=14)
    ws.row_dimensions[1].height = 26
    for i, (k, v) in enumerate(identitas, 2):
        isi(ws, i, 1, f'{k}: {"" if kosong else v}', kotak=False, rata=Alignment(vertical='center'))
    ws.page_setup.orientation = 'landscape' if mendatar else 'portrait'
    ws.page_setup.paperSize, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 9, 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins.left = ws.page_margins.right = 0.4
    ws.page_margins.top = ws.page_margins.bottom = 0.5
    ws.print_options.horizontalCentered = True
    return ws


def ttd(ws, r, c1, c2):
    for i, (a, b) in enumerate([('Mengetahui,', '........................, ..........................'), ('Kepala Sekolah', 'Guru Kelas'), ('', ''), ('', ''), ('', ''),
                                ('(........................................)', '(........................................)'), ('NIP.', 'NIP.')]):
        isi(ws, r + i, c1, a, kotak=False, rata=Alignment())
        isi(ws, r + i, c2, b, kotak=False, rata=Alignment())


def buku(judul, langkah, dasar):
    wb = Workbook()
    wb.remove(wb.active)
    ws = lembar(wb, 'Petunjuk', judul, [5, 95], mendatar=False)
    kepala(ws, 3, ['No', 'Cara memakai'])
    for i, t in enumerate(langkah, 1):
        isi(ws, 3 + i, 1, i, rata=TENGAH)
        isi(ws, 3 + i, 2, t)
        ws.row_dimensions[3 + i].height = 15 * (len(t) // 92 + 1) + 3
    r = 5 + len(langkah)
    masukan(ws, r, 1)
    isi(ws, r, 2, 'Sel kuning dengan tulisan biru boleh Anda isi. Sel lain berisi judul atau rumus, jadi biarkan.', kotak=False)
    isi(ws, r + 1, 2, 'Dasar: ' + dasar, kotak=False)
    isi(ws, r + 2, 2, 'Nama sekolah, guru, dan murid di lembar contoh adalah rekaan. Unduhan gratis dari guru.permadi.dev.', kotak=False)
    for i in range(3):
        ws.row_dimensions[r + i].height = 30
    return wb


def simpan(wb, nama):
    wb.properties.creator, wb.properties.title = 'guru.permadi.dev', nama
    wb.save(KELUARAN / f'{nama}.xlsx')


IDENTITAS = [('Sekolah', SEKOLAH), ('Mata pelajaran', 'IPAS'), ('Kelas / Fase', 'IV / B'), ('Tahun ajaran', TAHUN)]


def data_kelas():
    wb = buku('Identitas Guru dan Data Kelas', [
        'Buka lembar Contoh untuk melihat cara mengisinya.', 'Isi identitas guru di lembar Identitas.',
        'Isi data murid di lembar Data Murid. Salin dari data operator sekolah supaya sama dengan Dapodik.',
        'Jumlah murid laki-laki dan perempuan terhitung sendiri.',
        'Berkas ini memuat data pribadi anak. Simpan dengan kata sandi dan jangan bagikan di grup.'], 'praktik umum administrasi kelas; sesuaikan dengan ketentuan sekolah.')
    ws = lembar(wb, 'Identitas', 'IDENTITAS GURU KELAS', [32, 60], mendatar=False)
    for i, k in enumerate(['Nama lengkap dan gelar', 'NIP', 'NUPTK', 'Pangkat / golongan', 'Jabatan', 'Kelas yang diampu', 'Nama sekolah', 'NPSN', 'Alamat sekolah', 'Tahun ajaran', 'Nama kepala sekolah', 'NIP kepala sekolah'], 3):
        isi(ws, i, 1, k, tebal=True, fill=MUDA)
        masukan(ws, i, 2).number_format = '@'
        ws.row_dimensions[i].height = 22
    judul = ['No', 'NIS', 'NISN', 'Nama lengkap', 'L/P', 'Tempat, tanggal lahir', 'Agama', 'Nama orang tua/wali', 'Pekerjaan orang tua', 'Alamat', 'Nomor telepon']
    for nama, n in (('Contoh', len(MURID)), ('Data Murid', 32)):
        contoh = nama == 'Contoh'
        ws = lembar(wb, nama, 'DATA MURID', [5, 10, 14, 26, 6, 24, 11, 22, 20, 28, 16], IDENTITAS[:1] + IDENTITAS[2:], kosong=not contoh)
        kepala(ws, 6, judul)
        for i in range(n):
            isi(ws, 7 + i, 1, i + 1, rata=TENGAH)
            v = [f'26{i + 1:03}', f'00000000{i + 1:02}', MURID[i], JK[i], f'Kota Contoh, {i + 3} Mei 2016', 'Islam', f'Orang tua {MURID[i].split()[0]}', 'Wiraswasta', f'Jl. Contoh No. {i + 1}', '08xx-xxxx-xxxx'] if contoh else [None] * 10
            for c, x in enumerate(v, 2):
                masukan(ws, 7 + i, c, x, fmt='@')
        dv = DataValidation(type='list', formula1='"L,P"', allow_blank=True)
        ws.add_data_validation(dv)
        dv.add(f'E7:E{6 + n}')
        r = 8 + n
        for k, (t, f) in enumerate([('Laki-laki', f'=COUNTIF(E7:E{6 + n},"L")'), ('Perempuan', f'=COUNTIF(E7:E{6 + n},"P")'), ('Jumlah', f'=E{r}+E{r + 1}')]):
            isi(ws, r + k, 4, t, tebal=True, fill=MUDA)
            isi(ws, r + k, 5, f, tebal=True, rata=TENGAH)
        ws.freeze_panes = 'E7'
        ws.print_title_rows = '6:6'
    simpan(wb, 'identitas-guru-dan-data-kelas')


JADWAL = {'Senin': [('Matematika', 3), ('Bahasa Indonesia', 2), ('Pendidikan Pancasila', 2)], 'Selasa': [('IPAS', 3), ('Matematika', 2), ('Bahasa Indonesia', 2)],
          'Rabu': [('PJOK', 3), ('Bahasa Indonesia', 2), ('Bahasa Inggris', 2)], 'Kamis': [('Seni dan Budaya', 3), ('IPAS', 2), ('Pendidikan Pancasila', 2)],
          'Jumat': [('Pendidikan Agama', 3), ('Muatan Lokal', 2)], 'Sabtu': [('Kokurikuler', 7)]}
JP_MAPEL = [('Pendidikan Agama', 3), ('Pendidikan Pancasila', 4), ('Bahasa Indonesia', 6), ('Matematika', 5), ('IPAS', 5), ('PJOK', 3), ('Seni dan Budaya', 3), ('Bahasa Inggris', 2), ('Muatan Lokal', 2), ('Kokurikuler', 7)]
JAM = ['07.15-07.50', '07.50-08.25', '08.25-09.00', '09.15-09.50', '09.50-10.25', '10.25-11.00', '11.00-11.35']


def kalender():
    wb = buku('Minggu Efektif dan Jadwal Pelajaran', [
        'Siapkan kalender pendidikan dari dinas pendidikan daerah Anda.', 'Di lembar Minggu Efektif, isi jumlah minggu dan minggu yang tidak efektif setiap bulan.',
        'Isi JP per minggu mata pelajaran Anda. Jumlah JP satu semester terhitung sendiri dan dipakai untuk menyusun Prota.',
        'Di lembar Jadwal, pilih nama mata pelajaran di setiap jam. Tabel pemeriksa menunjukkan apakah jumlah JP sudah pas.'],
        'alokasi waktu kelas III dan IV, Permendikdasmen 13 Tahun 2025 (Lampiran II Tabel 3); 1 JP = 35 menit.')
    for kosong in (False, True):
        ws = lembar(wb, 'Minggu Efektif' if kosong else 'Contoh Minggu', 'ANALISIS MINGGU EFEKTIF', [14, 14, 16, 16, 58], IDENTITAS, mendatar=False, kosong=kosong)
        r, jumlah = 7, []
        for s in (1, 2):
            isi(ws, r, 1, f'Semester {s}', tebal=True, kotak=False)
            kepala(ws, r + 1, ['Bulan', 'Jumlah minggu', 'Tidak efektif', 'Efektif', 'Keterangan'])
            a = r + 2
            for i, (b, n, x, k) in enumerate(KALENDER[s]):
                isi(ws, a + i, 1, b)
                masukan(ws, a + i, 2, None if kosong else n, TENGAH)
                masukan(ws, a + i, 3, None if kosong else len(x), TENGAH)
                isi(ws, a + i, 4, f'=B{a + i}-C{a + i}', rata=TENGAH)
                masukan(ws, a + i, 5, None if kosong else k)
            z = a + 5
            isi(ws, z + 1, 1, 'Jumlah', tebal=True, fill=MUDA)
            for c in 'BCD':
                isi(ws, z + 1, ord(c) - 64, f'=SUM({c}{a}:{c}{z})', tebal=True, fill=MUDA, rata=TENGAH)
            isi(ws, z + 1, 5, None, fill=MUDA)
            jumlah.append(z + 1)
            r = z + 3
        isi(ws, r, 1, 'JP per minggu', tebal=True)
        masukan(ws, r, 2, None if kosong else JP_MINGGU, TENGAH)
        for s, j in enumerate(jumlah, 1):
            isi(ws, r + s, 1, f'JP semester {s}', tebal=True)
            isi(ws, r + s, 2, f'=D{j}*B{r}', tebal=True, rata=TENGAH)
        isi(ws, r + 3, 1, 'JP setahun', tebal=True, fill=MUDA)
        isi(ws, r + 3, 2, f'=B{r + 1}+B{r + 2}', tebal=True, fill=MUDA, rata=TENGAH)
    for kosong in (False, True):
        ws = lembar(wb, 'Jadwal' if kosong else 'Contoh Jadwal', 'JADWAL PELAJARAN', [6, 14] + [21] * 6, IDENTITAS[:1] + IDENTITAS[2:], kosong=kosong)
        kepala(ws, 6, ['Jam', 'Waktu', *JADWAL])
        for i, w in enumerate(JAM):
            r = 7 + i + (i > 2)
            ws.row_dimensions[r].height = 22
            isi(ws, r, 1, i + 1, rata=TENGAH)
            masukan(ws, r, 2, w, TENGAH)
            for h, d in enumerate(JADWAL.values()):
                urut = [m for m, n in d for _ in range(n)]
                masukan(ws, r, 3 + h, urut[i] if not kosong and i < len(urut) else None, TENGAH)
        ws.merge_cells('A10:H10')
        isi(ws, 10, 1, 'Istirahat 09.00-09.15', fill=ABU, rata=TENGAH)
        kepala(ws, 17, ['No', 'Mata pelajaran', 'JP seharusnya', 'JP di jadwal', 'Hasil'], 2)
        for i, (m, n) in enumerate(JP_MAPEL):
            r = 18 + i
            isi(ws, r, 2, i + 1, rata=TENGAH)
            isi(ws, r, 3, m)
            masukan(ws, r, 4, n, TENGAH)
            isi(ws, r, 5, f'=COUNTIF($C$7:$H$14,C{r})', rata=TENGAH)
            isi(ws, r, 6, f'=IF(E{r}=D{r},"Pas",IF(E{r}<D{r},"Kurang "&(D{r}-E{r}),"Lebih "&(E{r}-D{r})))', rata=TENGAH)
        r = 18 + len(JP_MAPEL)
        for c, v in ((2, None), (3, 'Jumlah'), (4, f'=SUM(D18:D{r - 1})'), (5, f'=SUM(E18:E{r - 1})'), (6, None)):
            isi(ws, r, c, v, tebal=True, fill=MUDA, rata=TENGAH)
        dv = DataValidation(type='list', formula1=f'=$C$18:$C${r - 1}', allow_blank=True)
        ws.add_data_validation(dv)
        dv.add('C7:H9')
        dv.add('C11:H14')
    simpan(wb, 'minggu-efektif-dan-jadwal-pelajaran')


def prota():
    wb = buku('Program Tahunan (Prota)', [
        'Hitung dulu minggu efektif dan jumlah JP setiap semester.', 'Isi JP tersedia di bagian bawah setiap semester.',
        'Tulis tujuan pembelajaran sesuai urutan ATP, lalu isi JP masing-masing.', 'Kolom Hasil harus menunjukkan "Pas". Bila belum, tambah atau kurangi JP.'],
        'tujuan pembelajaran contoh diturunkan dari CP IPAS Fase B (Kepka BSKAP 046/H/KR/2025). Pembagian JP adalah contoh, bukan ketetapan.')
    for kosong in (False, True):
        ws = lembar(wb, 'Kosong' if kosong else 'Contoh', 'PROGRAM TAHUNAN', [12, 10, 74, 12, 30], IDENTITAS, kosong=kosong)
        ws.page_setup.fitToHeight = 1
        kepala(ws, 7, ['Semester', 'No. TP', 'Tujuan pembelajaran', 'JP', 'Keterangan'])
        r = 8
        for s in (1, 2):
            n = 10 if kosong else len(TP[s])
            for i in range(n):
                no, t, jp = (None,) * 3 if kosong else TP[s][i]
                isi(ws, r + i, 1, s if i == 0 else None, rata=TENGAH)
                masukan(ws, r + i, 2, no, TENGAH, '@')
                masukan(ws, r + i, 3, t)
                masukan(ws, r + i, 4, jp, TENGAH)
                masukan(ws, r + i, 5)
                ws.row_dimensions[r + i].height = 20
            ws.merge_cells(start_row=r, start_column=1, end_row=r + n - 1, end_column=1)
            e = r + n
            isi(ws, e, 3, f'Jumlah JP semester {s}', tebal=True, fill=MUDA)
            isi(ws, e, 4, f'=SUM(D{r}:D{e - 1})', tebal=True, fill=MUDA, rata=TENGAH)
            isi(ws, e, 5, f'=IF(D{e + 1}="","",IF(D{e}=D{e + 1},"Pas",IF(D{e}<D{e + 1},"Kurang "&(D{e + 1}-D{e})&" JP","Lebih "&(D{e}-D{e + 1})&" JP")))', tebal=True, fill=MUDA)
            isi(ws, e + 1, 3, 'JP tersedia (minggu efektif x JP per minggu)')
            masukan(ws, e + 1, 4, None if kosong else 90, TENGAH)
            isi(ws, e + 1, 5, 'Contoh: 18 minggu x 5 JP')
            r = e + 3
        ttd(ws, r, 3, 5)
        ws.print_title_rows = '7:7'
    simpan(wb, 'program-tahunan-prota')


def promes():
    wb = buku('Program Semester (Promes)', [
        'Salin tujuan pembelajaran dan JP dari Prota.', 'Di baris Efektif, tulis 1 untuk minggu efektif dan 0 untuk minggu libur. Minggu bernilai 0 otomatis menjadi abu-abu.',
        'Isi JP setiap minggu sesuai urutan tujuan pembelajaran.', 'Kolom Selisih harus 0. Baris Jumlah per minggu tidak boleh melebihi JP mingguan.'],
        'tujuan pembelajaran contoh diturunkan dari CP IPAS Fase B (Kepka BSKAP 046/H/KR/2025). Minggu libur adalah contoh; ikuti kalender dinas.')
    for s, kosong in ((1, False), (2, False), (1, True), (2, True)):
        ws = lembar(wb, f'{"Kosong" if kosong else "Contoh"} Semester {s}', f'PROGRAM SEMESTER {s}', [8, 46, 7] + [4] * 24 + [9, 9], IDENTITAS, kosong=kosong)
        for c, j in ((1, 'No. TP'), (2, 'Tujuan pembelajaran'), (3, 'JP'), (28, 'Terisi'), (29, 'Selisih')):
            ws.merge_cells(start_row=7, start_column=c, end_row=8, end_column=c)
            for r in (7, 8):
                isi(ws, r, c, j if r == 7 else None, tebal=True, fill=HIJAU, rata=TENGAH, warna='FFFFFF')
        isi(ws, 9, 2, 'Efektif (1) atau libur (0)', tebal=True)
        for c in (1, 3, 28, 29):
            isi(ws, 9, c)
        efektif, c = [], 4
        for b, n, x, _ in KALENDER[s]:
            ws.merge_cells(start_row=7, start_column=c, end_row=7, end_column=c + 3)
            for m in range(1, 5):
                isi(ws, 7, c, b if m == 1 else None, tebal=True, fill=HIJAU, rata=TENGAH, warna='FFFFFF')
                isi(ws, 8, c, m, tebal=True, fill=HIJAU, rata=TENGAH, warna='FFFFFF')
                on = m not in x
                masukan(ws, 9, c, None if kosong else int(on), TENGAH)
                efektif += [c] if on else []
                c += 1
        baris = [(None, None, None)] * 10 if kosong else TP[s]
        urut = iter(efektif)
        for i, (no, t, jp) in enumerate(baris):
            r = 10 + i
            ws.row_dimensions[r].height = 30
            masukan(ws, r, 1, no, TENGAH, '@')
            masukan(ws, r, 2, t)
            masukan(ws, r, 3, jp, TENGAH)
            pakai = {next(urut) for _ in range((jp or 0) // JP_MINGGU)}
            for c in range(4, 28):
                masukan(ws, r, c, JP_MINGGU if c in pakai else None, TENGAH)
            isi(ws, r, 28, f'=SUM(D{r}:AA{r})', rata=TENGAH)
            isi(ws, r, 29, f'=C{r}-AB{r}', rata=TENGAH)
        e = 10 + len(baris)
        isi(ws, e, 1, None, fill=MUDA)
        isi(ws, e, 2, 'Jumlah', tebal=True, fill=MUDA)
        for c in range(3, 30):
            isi(ws, e, c, f'=SUM({L(c)}10:{L(c)}{e - 1})', tebal=True, fill=MUDA, rata=TENGAH, ukuran=9)
        ws.conditional_formatting.add(f'D9:AA{e - 1}', FormulaRule(formula=['AND(D$9=0,D$9<>"")'], fill=PatternFill('solid', bgColor='D4D4D4'), stopIfTrue=True))
        ws.conditional_formatting.add(f'AC10:AC{e}', FormulaRule(formula=['AC10<>0'], font=Font(color='DC2626', bold=True)))
        ttd(ws, e + 2, 2, 16)
        ws.freeze_panes = 'D10'
    simpan(wb, 'program-semester-promes')


def hadir():
    wb = buku('Daftar Hadir Bulanan', [
        'Salin lembar Kosong untuk setiap bulan, lalu ganti namanya, misalnya Juli.', 'Isi kode H (hadir), S (sakit), I (izin), atau A (tanpa keterangan) pada tanggal sekolah.',
        'Kosongkan hari libur. Persentase hanya menghitung hari yang terisi.', 'Jumlah S, I, dan A dapat disalin ke bagian ketidakhadiran di rapor.'], 'praktik umum administrasi kelas; ketidakhadiran termasuk komponen rapor dalam Panduan Pembelajaran dan Asesmen edisi revisi 2025.')
    beda = {(1, 7): 'S', (1, 8): 'S', (3, 14): 'I', (5, 21): 'A', (6, 25): 'S'}
    libur = {2, 9, 16, 17, 23, 30}
    for kosong in (False, True):
        ws = lembar(wb, 'Kosong' if kosong else 'Contoh', 'DAFTAR HADIR MURID', [5, 26, 5] + [3.6] * 31 + [5] * 4 + [9], [('Sekolah', SEKOLAH), ('Kelas', 'IV'), ('Bulan', 'Agustus 2026')], kosong=kosong)
        kepala(ws, 6, ['No', 'Nama murid', 'L/P', *range(1, 32), 'H', 'S', 'I', 'A', '% hadir'])
        n = 32 if kosong else len(MURID)
        for i in range(n):
            r = 7 + i
            isi(ws, r, 1, i + 1, rata=TENGAH)
            masukan(ws, r, 2, None if kosong else MURID[i])
            masukan(ws, r, 3, None if kosong else JK[i], TENGAH)
            for d in range(1, 32):
                masukan(ws, r, 3 + d, None if kosong or d in libur else beda.get((i, d), 'H'), TENGAH)
            for k, h in enumerate('HSIA'):
                isi(ws, r, 35 + k, f'=COUNTIF($D{r}:$AH{r},"{h}")', rata=TENGAH)
            isi(ws, r, 39, f'=IF(SUM(AI{r}:AL{r})=0,"",AI{r}/SUM(AI{r}:AL{r}))', rata=TENGAH, fmt='0.0%')
        e = 7 + n
        ws.merge_cells(start_row=e, start_column=1, end_row=e, end_column=34)
        for c in range(1, 35):
            isi(ws, e, c, 'Jumlah satu kelas' if c == 1 else None, tebal=True, fill=MUDA)
        for c in range(35, 39):
            isi(ws, e, c, f'=SUM({L(c)}7:{L(c)}{e - 1})', tebal=True, fill=MUDA, rata=TENGAH)
        isi(ws, e, 39, f'=IF(SUM(AI{e}:AL{e})=0,"",AI{e}/SUM(AI{e}:AL{e}))', tebal=True, fill=MUDA, rata=TENGAH, fmt='0.0%')
        dv = DataValidation(type='list', formula1='"H,S,I,A"', allow_blank=True, showErrorMessage=True, errorTitle='Kode salah', error='Isi dengan H, S, I, atau A.')
        ws.add_data_validation(dv)
        dv.add(f'D7:AH{e - 1}')
        for h, w in (('S', 'FDE68A'), ('I', 'BFDBFE'), ('A', 'FCA5A5')):
            ws.conditional_formatting.add(f'D7:AH{e - 1}', FormulaRule(formula=[f'D7="{h}"'], fill=PatternFill('solid', bgColor=w)))
        ttd(ws, e + 2, 2, 26)
        ws.freeze_panes = 'D7'
        ws.print_title_rows = '6:6'
    simpan(wb, 'daftar-hadir-bulanan')


def nilai():
    wb = buku('Pengolahan Nilai dan Deskripsi Rapor', [
        'Isi bobot dan batas ketercapaian sesuai kesepakatan sekolah. Jumlah kedua bobot harus 100%.', 'Tulis tujuan pembelajaran singkat di baris Materi. Mulai dengan kata kerja huruf kecil, karena dipakai menyusun deskripsi.',
        'Isi nilai sumatif setiap lingkup materi dan nilai sumatif akhir semester. Hasil asesmen formatif tidak dimasukkan ke nilai rapor.',
        'Nilai akhir dan deskripsi terisi sendiri dari capaian tertinggi dan terendah. Baca lagi dan sesuaikan kalimatnya dengan pengamatan Anda.',
        'Bila sekolah tidak mengadakan sumatif akhir semester, isi bobotnya 0% dan bobot lingkup materi 100%.'],
        'nilai rapor diolah dari asesmen sumatif (Panduan Pembelajaran dan Asesmen edisi revisi 2025). Bobot dan batas adalah contoh, bukan ketetapan.')
    materi = ['menjelaskan perubahan bentuk energi', 'membedakan jenis gaya', 'menjelaskan pengaruh gaya terhadap benda', 'menjelaskan peran dan interaksi sosial', 'menunjukkan letak daerah pada peta']
    angka = [(85, 78, 80, 90, 74, 82), (92, 88, 90, 86, 95, 90), (70, 65, 72, 80, 68, 70), (78, 82, 75, 70, 80, 76), (88, 90, 84, 92, 86, 89), (60, 66, 58, 75, 64, 62), (80, 80, 80, 80, 80, 80), (74, 85, 79, 83, 70, 77)]
    for kosong in (False, True):
        ws = lembar(wb, 'Kosong' if kosong else 'Contoh', 'PENGOLAHAN NILAI RAPOR', [5, 24] + [13] * 5 + [11, 11, 11, 15, 78], IDENTITAS, kosong=kosong)
        for r, t, v in ((2, 'Bobot rata-rata lingkup materi', 0.6), (3, 'Bobot sumatif akhir semester', 0.4), (4, 'Batas ketercapaian tujuan', 70)):
            ws.merge_cells(start_row=r, start_column=8, end_row=r, end_column=10)
            isi(ws, r, 8, t, tebal=True, kotak=False)
            masukan(ws, r, 11, v, TENGAH, '0%' if v < 1 else '0')
        isi(ws, 5, 8, '=IF(ROUND(K2+K3,4)=1,"Bobot sudah 100%","Jumlah bobot belum 100%")', kotak=False, rata=Alignment())
        kepala(ws, 7, ['No', 'Nama murid', 'Sumatif 1', 'Sumatif 2', 'Sumatif 3', 'Sumatif 4', 'Sumatif 5', 'Rata-rata', 'Akhir semester', 'Nilai akhir', 'Hasil', 'Deskripsi capaian kompetensi'])
        isi(ws, 8, 1)
        isi(ws, 8, 2, 'Materi', tebal=True)
        for i in range(5):
            masukan(ws, 8, 3 + i, None if kosong else materi[i], TENGAH)
        for c in range(8, 13):
            isi(ws, 8, c)
        ws.row_dimensions[8].height = 56
        n = 32 if kosong else len(MURID)
        for i in range(n):
            r = 9 + i
            ws.row_dimensions[r].height = 32
            isi(ws, r, 1, i + 1, rata=TENGAH)
            masukan(ws, r, 2, None if kosong else MURID[i])
            for k in range(5):
                masukan(ws, r, 3 + k, None if kosong else angka[i][k], TENGAH)
            isi(ws, r, 8, f'=IF(COUNT(C{r}:G{r})=0,"",AVERAGE(C{r}:G{r}))', rata=TENGAH, fmt='0.0')
            masukan(ws, r, 9, None if kosong else angka[i][5], TENGAH)
            isi(ws, r, 10, f'=IF(OR(H{r}="",AND($K$3>0,I{r}="")),"",ROUND(H{r}*$K$2+N(I{r})*$K$3,0))', tebal=True, rata=TENGAH)
            isi(ws, r, 11, f'=IF(J{r}="","",IF(J{r}>=$K$4,"Tercapai","Perlu bimbingan"))', rata=TENGAH)
            tinggi, rendah = (f'INDEX($C$8:$G$8,MATCH({f}(C{r}:G{r}),C{r}:G{r},0))' for f in ('MAX', 'MIN'))
            isi(ws, r, 12, f'=IF(H{r}="","",IF(MAX(C{r}:G{r})=MIN(C{r}:G{r}),"Menunjukkan penguasaan yang merata pada semua tujuan pembelajaran.",'
                f'"Menunjukkan penguasaan yang "&IF(MAX(C{r}:G{r})>=90,"sangat baik",IF(MAX(C{r}:G{r})>=$K$4,"baik","mulai berkembang"))&" dalam "&{tinggi}&". Perlu penguatan dalam "&{rendah}&"."))')
        dv = DataValidation(type='decimal', operator='between', formula1='0', formula2='100', allow_blank=True, showErrorMessage=True, errorTitle='Nilai salah', error='Isi angka 0 sampai 100.')
        ws.add_data_validation(dv)
        dv.add(f'C9:G{8 + n}')
        dv.add(f'I9:I{8 + n}')
        ws.conditional_formatting.add(f'C9:G{8 + n}', FormulaRule(formula=['AND(C9<>"",C9<$K$4)'], font=Font(color='DC2626', bold=True)))
        ws.freeze_panes = 'C9'
        ws.print_title_rows = '7:8'
    simpan(wb, 'pengolahan-nilai-dan-deskripsi-rapor')


if __name__ == '__main__':
    KELUARAN.mkdir(parents=True, exist_ok=True)
    for buat in (data_kelas, kalender, prota, promes, hadir, nilai):
        buat()
    print('selesai', len(list(KELUARAN.glob('*.xlsx'))), 'berkas')
