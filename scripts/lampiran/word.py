"""Buat lampiran Word: contoh-*.docx (terisi) dan format-*.docx (kosong). Jalankan: python scripts/lampiran/word.py"""
import re

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH as RATA
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

from data import KELUARAN, MURID, SEKOLAH, TAHUN, TP

TITIK = '.' * 40


class Dok:
    def __init__(self, judul, kosong, mendatar=False):
        self.d, self.kosong = Document(), kosong
        s = self.d.sections[0]
        s.page_width, s.page_height = (Cm(29.7), Cm(21)) if mendatar else (Cm(21), Cm(29.7))
        s.orientation = WD_ORIENT.LANDSCAPE if mendatar else WD_ORIENT.PORTRAIT
        s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2)
        self.lebar = 25.7 if mendatar else 17
        for nama, ukuran in (('Normal', 11), ('Heading 1', 14), ('Heading 2', 12)):
            g = self.d.styles[nama]
            g.font.name, g.font.size, g.font.color.rgb = 'Arial', Pt(ukuran), RGBColor(0, 0, 0)
            rf = g.element.get_or_add_rPr().get_or_add_rFonts()
            for a in list(rf.attrib):
                if 'Theme' in a:
                    del rf.attrib[a]
            for a in ('ascii', 'hAnsi', 'eastAsia', 'cs'):
                rf.set(qn('w:' + a), 'Arial')
        self.d.styles['Normal'].paragraph_format.space_after = Pt(4)
        h = self.d.styles['Heading 2'].paragraph_format
        h.space_before, h.space_after, h.keep_with_next = Pt(12), Pt(4), True
        p = self.d.add_heading(judul, 1)
        p.alignment = RATA.CENTER
        f = s.footer.paragraphs[0]
        f.alignment = RATA.CENTER
        r = f.add_run(('Format kosong' if kosong else 'Contoh isian; nama orang dan sekolah rekaan') + ' | guru.permadi.dev')
        r.font.size, r.font.color.rgb = Pt(8), RGBColor(90, 90, 90)
        self.d.core_properties.author, self.d.core_properties.title = 'guru.permadi.dev', judul

    def h(self, t):
        self.d.add_heading(t, 2)

    def p(self, t, petunjuk=None, sambung=False):
        """Tulis isi contoh; pada format kosong tulis petunjuk pengisian."""
        if self.kosong and petunjuk is not None:
            r = self.d.add_paragraph().add_run(f'[{petunjuk}]')
            r.italic, r.font.color.rgb = True, RGBColor(100, 100, 100)
        else:
            self.d.add_paragraph(t).paragraph_format.keep_with_next = sambung

    def butir(self, daftar, petunjuk, n=2):
        if self.kosong:
            self.p('', petunjuk)
            daftar = [TITIK] * n
        for i, t in enumerate(daftar, 1):
            f = self.d.add_paragraph(f'{i}.\t{t}').paragraph_format
            f.left_indent, f.first_line_indent, f.space_after = Cm(0.8), Cm(-0.8), Pt(2)
            f.tab_stops.add_tab_stop(Cm(0.8))

    def tabel(self, kepala, baris, lebar, n=None, tinggi=0.9, tetap=0, ukuran=10):
        """n = jumlah baris pada format kosong; tetap = kolom awal yang tidak dikosongkan."""
        if self.kosong:
            baris = [[re.sub(r'\d+ menit', '.... menit', str(b[i])) if i < tetap else '' for i in range(len(lebar))] for b in baris] if n is None else [[''] * len(lebar)] * n
        t = self.d.add_table(rows=0, cols=len(lebar))
        t.style, t.alignment, t.autofit = 'Table Grid', WD_TABLE_ALIGNMENT.CENTER, False
        skala = self.lebar / sum(lebar)
        semua = ([kepala] if kepala else []) + list(baris)
        for k, b in enumerate(semua):
            row = t.add_row()
            trp = row._tr.get_or_add_trPr()
            trp.append(OxmlElement('w:cantSplit'))
            judul = bool(kepala) and k == 0
            if judul:
                trp.append(OxmlElement('w:tblHeader'))
            elif self.kosong:
                row.height = Cm(tinggi)
            for i, v in enumerate(b):
                c = row.cells[i]
                c.width = Cm(lebar[i] * skala)
                c.paragraphs[0].paragraph_format.space_after = Pt(2)
                c.paragraphs[0].paragraph_format.keep_with_next = k < len(semua) - 1 and (len(semua) <= 6 or k == 0)
                r = c.paragraphs[0].add_run(str(v))
                r.font.size = Pt(ukuran)
                if judul or (not kepala and i == 0 and len(b) > 1):
                    r.bold = True
                    sh = OxmlElement('w:shd')
                    for a, x in (('val', 'clear'), ('color', 'auto'), ('fill', 'DCFCE7')):
                        sh.set(qn('w:' + a), x)
                    c._tc.get_or_add_tcPr().append(sh)
                if judul:
                    c.paragraphs[0].alignment = RATA.CENTER
        for i, w in enumerate(lebar):
            t.columns[i].width = Cm(w * skala)
        self.d.add_paragraph().paragraph_format.space_after = Pt(2)

    def identitas(self, daftar):
        self.tabel(None, daftar, [5, 12], tetap=1, tinggi=0.7)

    def ttd(self, kiri='Kepala Sekolah', kanan='Guru Kelas'):
        t = self.d.add_table(rows=1, cols=2)
        t.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
        for c, a in zip(t.rows[0].cells, (f'Mengetahui,\n{kiri}', f'....................., .....................\n{kanan}')):
            c.text = f'{a}\n\n\n\n(....................................)' + ('' if 'Orang Tua' in a else '\nNIP.')

    def simpan(self, nama):
        self.d.save(KELUARAN / f'{"format" if self.kosong else "contoh"}-{nama}.docx')


def atp(k):
    d = Dok('ALUR TUJUAN PEMBELAJARAN (ATP)', k, mendatar=True)
    d.identitas([('Sekolah', SEKOLAH), ('Mata pelajaran', 'IPAS'), ('Fase / Kelas', 'B / IV'), ('Tahun ajaran', TAHUN)])
    d.h('Capaian yang dituju')
    d.p('Contoh ini mengambil lingkup CP IPAS Fase B: perubahan bentuk energi, gaya, peran dan interaksi sosial, letak daerah pada peta, bentang alam dan budaya, serta pelestarian sumber daya alam. Rujukan: Kepka BSKAP Nomor 046/H/KR/2025. Satu fase berlaku dua tahun, jadi bahan lain dari CP Fase B dibahas di kelas III.',
        'Salin atau ringkas CP mata pelajaran untuk fase Anda dari Kepka BSKAP 046/H/KR/2025 beserta perubahannya')
    d.h('Alur tujuan pembelajaran')
    isi = {'4.1': ('Sumber dan perubahan bentuk energi', 'Penalaran Kritis', 'Menyebut bentuk energi awal dan akhir pada minimal 4 alat dengan alasan'),
           '4.2': ('Manfaat energi', 'Komunikasi', 'Menjelaskan manfaat perubahan energi pada 2 kegiatan sehari-hari'),
           '4.3': ('Jenis gaya', 'Penalaran Kritis', 'Mengelompokkan contoh kegiatan menurut 5 jenis gaya'),
           '4.4': ('Pengaruh gaya', 'Kolaborasi', 'Melakukan percobaan dan menulis kesimpulan dari datanya'),
           '4.5': ('Peran dan interaksi sosial', 'Kewargaan', 'Menjelaskan tugas 3 orang di sekitar dan hubungannya'),
           '4.6': ('Peta daerah', 'Penalaran Kritis', 'Menunjukkan kabupaten/kota dan provinsinya pada peta'),
           '4.7': ('Bentang alam', 'Penalaran Kritis', 'Mengelompokkan bentang alam beserta cirinya'),
           '4.8': ('Bentang alam, profesi, budaya', 'Komunikasi', 'Menjelaskan 2 hubungan bentang alam dengan pekerjaan warga'),
           '4.9': ('Kearifan lokal', 'Kewargaan', 'Mengusulkan 2 cara melestarikan budaya setempat'),
           '4.10': ('Perubahan iklim', 'Penalaran Kritis', 'Menjelaskan sebab dan dampak perubahan iklim'),
           '4.11': ('Pelestarian sumber daya alam', 'Kreativitas', 'Membuat dan menjelaskan satu solusi dari masalah nyata')}
    b = [(n, t, *isi[n], s, jp) for s in (1, 2) for n, t, jp in TP[s] if n]
    d.tabel(['No.', 'Tujuan pembelajaran', 'Lingkup materi', 'Dimensi profil lulusan', 'Bukti ketercapaian', 'Smt', 'JP'], b, [1.3, 8, 4.2, 3.4, 6.6, 1.1, 1.1], n=8, ukuran=9)
    d.p('Jumlah JP tujuan pembelajaran: 160 JP. Asesmen sumatif dan cadangan: 20 JP. Seluruhnya 180 JP, sama dengan alokasi IPAS kelas IV dalam setahun.', 'Jumlahkan JP, lalu cocokkan dengan JP tersedia di Prota')
    d.h('Alasan urutan')
    d.p('Energi dan gaya didahulukan karena murid dapat mengamati dan mencobanya langsung. Bentang alam dibahas sebelum pelestarian supaya murid mengenal lingkungannya dulu, lalu mencari solusi.', 'Jelaskan singkat mengapa urutannya demikian')
    d.ttd()
    d.simpan('alur-tujuan-pembelajaran-atp')


def rpp(k):
    d = Dok('RENCANA PELAKSANAAN PEMBELAJARAN (RPP)', k)
    d.identitas([('Sekolah', SEKOLAH), ('Mata pelajaran', 'IPAS'), ('Kelas / Semester', 'IV / 1'), ('Materi', 'Perubahan bentuk energi pada alat sehari-hari'), ('Alokasi waktu', '5 JP (2 pertemuan: 3 JP dan 2 JP, 1 JP = 35 menit)')])
    d.h('A. Identifikasi')
    d.p('Kesiapan murid: sebagian besar murid sudah mengenal panas, cahaya, bunyi, dan gerak. Banyak yang belum menyebutnya sebagai bentuk energi.', 'Tulis pengetahuan awal, minat, dan kebutuhan belajar murid dari asesmen awal')
    d.p('Ciri materi: konsepnya abstrak, tetapi tandanya dapat dilihat, didengar, dan diraba lewat alat di kelas.', 'Tulis ciri materi dan bagian yang biasanya sulit')
    d.p('Dimensi profil lulusan: Penalaran Kritis dan Kolaborasi.', 'Pilih satu atau dua dari delapan dimensi profil lulusan')
    d.h('B. Desain pembelajaran')
    d.butir(['Murid menyebutkan bentuk energi awal dan akhir pada minimal 4 alat sehari-hari dari hasil pengamatan.', 'Murid menjelaskan tanda yang membuktikan perubahan energi itu terjadi.'], 'Tujuan pembelajaran: kemampuan yang dapat diamati dan materinya')
    d.tabel(None, [('Praktik pedagogis', 'Pembelajaran berbasis penyelidikan dengan kerja kelompok 2 sampai 4 orang.'),
                   ('Lintas disiplin ilmu', 'Bahasa Indonesia: menulis kalimat penjelasan dan menyampaikannya.'),
                   ('Lingkungan pembelajaran', 'Meja disusun menjadi 4 pos alat. Murid bebas bertanya dan boleh salah menebak.'),
                   ('Kemitraan', 'Orang tua membantu anak mengamati satu alat listrik di rumah.'),
                   ('Pemanfaatan digital', 'Foto alat dari ponsel guru bila alat aslinya tidak ada. Tidak wajib.'),
                   ('Alat dan bahan', 'Senter, kipas angin kecil, radio atau pengeras suara, setrika (hanya dioperasikan guru), lembar pengamatan.')], [5, 12], tetap=1, tinggi=1.1)
    d.h('C. Pengalaman belajar')
    d.p('Pertemuan 1 (.... JP = ........ menit)' if k else 'Pertemuan 1 (3 JP = 105 menit)', sambung=True)
    d.tabel(['Tahap dan waktu', 'Kegiatan', 'Prinsip'], [
        ('Awal\n15 menit', 'Guru menyalakan senter dan bertanya, "Dari mana cahaya ini berasal?" Murid menulis dugaannya. Guru menyampaikan tujuan belajar hari ini.', 'Berkesadaran'),
        ('Memahami\n30 menit', 'Guru memperagakan satu contoh lengkap: senter mengubah energi kimia di baterai menjadi energi listrik, lalu cahaya. Murid menyebut tanda yang terlihat.', 'Bermakna'),
        ('Mengaplikasi\n45 menit', 'Kelompok berpindah ke 4 pos alat, 10 menit tiap pos, 5 menit untuk berpindah. Mereka mencatat energi awal, energi akhir, dan tandanya. Setrika hanya dinyalakan guru.', 'Menggembirakan'),
        ('Merefleksi\n15 menit', 'Setiap kelompok menyampaikan satu temuan. Murid membandingkannya dengan dugaan awal. Guru memberi tugas mengamati satu alat di rumah bersama orang tua.', 'Berkesadaran')], [3, 10.4, 3.6], tetap=1, tinggi=2)
    d.p('Pertemuan 2 (.... JP = ........ menit)' if k else 'Pertemuan 2 (2 JP = 70 menit)', sambung=True)
    d.tabel(['Tahap dan waktu', 'Kegiatan', 'Prinsip'], [
        ('Awal\n10 menit', 'Tiga murid menceritakan alat yang diamati di rumah. Guru mengulang istilah yang masih tertukar.', 'Berkesadaran'),
        ('Memahami\n15 menit', 'Kelas mengelompokkan alat menurut energi akhirnya: cahaya, panas, bunyi, atau gerak. Satu alat boleh masuk dua kelompok bila ada tandanya.', 'Bermakna'),
        ('Mengaplikasi\n30 menit', 'Murid mengerjakan tugas mandiri: memilih 4 alat, menulis energi awal dan akhir, serta tandanya.', 'Bermakna'),
        ('Merefleksi\n15 menit', 'Murid menulis satu hal yang sudah dipahami dan satu pertanyaan. Guru membahas dua pertanyaan yang paling banyak muncul.', 'Berkesadaran')], [3, 10.4, 3.6], tetap=1, tinggi=2)
    d.h('D. Asesmen')
    d.tabel(['Jenis', 'Cara', 'Yang dilihat'], [
        ('Awal', 'Dugaan tertulis tentang senter', 'Apakah murid sudah mengenal bentuk energi'),
        ('Formatif', 'Pengamatan kelompok dan lembar pengamatan', 'Ketepatan energi awal dan akhir, serta bukti yang ditulis'),
        ('Akhir materi', 'Tugas mandiri pertemuan 2', 'Ketercapaian tujuan, memakai rubrik di bawah')], [3, 6, 8], tetap=1, tinggi=1.2)
    d.p('Rubrik tugas mandiri', sambung=True)
    d.tabel(['Kriteria', 'Sudah mencapai', 'Hampir mencapai', 'Perlu bimbingan'], [
        ('Energi awal dan akhir', 'Benar pada 4 alat', 'Benar pada 2 atau 3 alat', 'Benar pada 0 atau 1 alat'),
        ('Tanda perubahan', 'Tandanya sesuai pada 4 alat', 'Tandanya sesuai pada 2 atau 3 alat', 'Belum menulis tanda yang sesuai')], [4, 4.5, 4.5, 4], tetap=0, tinggi=1.2)
    d.h('E. Tindak lanjut')
    d.p('Murid yang sudah mencapai tujuan mencari alat yang menghasilkan dua bentuk energi sekaligus dan menjelaskannya kepada teman.', 'Kegiatan untuk murid yang sudah mencapai tujuan')
    d.p('Murid yang belum mencapai tujuan mengulang dengan dua alat bersama guru, memakai kartu bergambar "energi awal, alat, energi akhir".', 'Bantuan untuk murid yang belum mencapai tujuan')
    d.h('F. Refleksi guru')
    d.p('Diisi setelah mengajar: bagian yang berjalan baik, bagian yang perlu diubah, dan nama murid yang perlu dibantu.', 'Diisi setelah mengajar')
    d.ttd()
    if not k:
        d.d.add_page_break()
        d.h('Lampiran: lembar pengamatan murid')
        d.p('Nama: ..............................        Kelompok: ..............')
        d.tabel(['Alat', 'Energi awal', 'Energi akhir', 'Tanda yang kulihat, kudengar, atau kurasakan'], [('Senter', '', '', ''), ('Kipas angin', '', '', ''), ('Radio', '', '', ''), ('Setrika (diperagakan guru)', '', '', '')], [4, 3.5, 3.5, 6])
    d.simpan('rpp-pembelajaran-mendalam')


def jurnal(k):
    d = Dok('JURNAL HARIAN MENGAJAR', k, mendatar=True)
    d.identitas([('Sekolah', SEKOLAH), ('Kelas / Semester', 'IV / 1'), ('Tahun ajaran', TAHUN)])
    d.tabel(['No', 'Hari, tanggal', 'Jam ke-', 'Mata pelajaran', 'Tujuan atau materi', 'Kegiatan', 'Hasil dan kejadian penting', 'Tindak lanjut', 'Tidak hadir'], [
        (1, 'Selasa, 4 Agustus 2026', '1-3', 'IPAS', 'Perubahan bentuk energi pada alat', 'Mengamati 4 pos alat secara berkelompok', '6 dari 8 murid tepat menulis energi awal dan akhir. Citra dan Fajar masih menukar keduanya.', 'Bimbing Citra dan Fajar 10 menit pada hari Kamis', '-'),
        (2, 'Selasa, 4 Agustus 2026', '4-5', 'Matematika', 'Pecahan senilai', 'Melipat kertas dan menggambar', 'Semua murid menemukan pecahan senilai dari 1/2.', 'Lanjut ke garis bilangan', '-'),
        (3, 'Kamis, 6 Agustus 2026', '4-5', 'IPAS', 'Perubahan bentuk energi pada alat', 'Tugas mandiri 4 alat', '7 murid mencapai tujuan. Fajar tepat pada 2 alat.', 'Fajar mengulang dengan kartu bergambar', '-'),
        (4, 'Jumat, 7 Agustus 2026', '4-5', 'Muatan Lokal', 'Membaca teks pendek', 'Membaca bergiliran', 'Listrik padam 20 menit. Kegiatan mendengar diganti membaca.', 'Kegiatan mendengar minggu depan', 'Bella (sakit)')],
        [1, 3.2, 1.4, 2.6, 3.6, 3.8, 5, 3.6, 2], n=5, tinggi=1.1, ukuran=9)
    d.p('Cara mengisi: tulis setelah pelajaran selesai, cukup satu atau dua kalimat. Sebut jumlah murid dan nama yang perlu dibantu. Hindari kata umum seperti "lancar" tanpa bukti.')
    d.ttd()
    d.simpan('jurnal-harian-mengajar')


def rapor(k):
    d = Dok('LAPORAN HASIL BELAJAR (RAPOR)', k)
    d.identitas([('Nama satuan pendidikan', SEKOLAH), ('Nama murid', MURID[0]), ('NIS / NISN', '26001 / 0000000001'), ('Kelas / Fase', 'IV / B'), ('Semester', '1'), ('Tahun ajaran', TAHUN)])
    d.h('A. Intrakurikuler')
    d.tabel(['No', 'Mata pelajaran', 'Nilai', 'Deskripsi capaian kompetensi'], [
        (1, 'Pendidikan Agama dan Budi Pekerti', 86, 'Menunjukkan penguasaan yang baik dalam membaca surah pendek. Perlu penguatan dalam menjelaskan isi pokoknya.'),
        (2, 'Pendidikan Pancasila', 84, 'Menunjukkan penguasaan yang baik dalam menerapkan musyawarah di kelas. Perlu penguatan dalam membedakan hak dan kewajiban.'),
        (3, 'Bahasa Indonesia', 81, 'Menunjukkan penguasaan yang baik dalam menemukan ide pokok bacaan. Perlu penguatan dalam menyusun paragraf yang runtut.'),
        (4, 'Matematika', 78, 'Menunjukkan penguasaan yang baik dalam membandingkan pecahan. Perlu penguatan dalam menghitung keliling bangun datar.'),
        (5, 'Ilmu Pengetahuan Alam dan Sosial', 82, 'Menunjukkan penguasaan yang sangat baik dalam menjelaskan peran dan interaksi sosial. Perlu penguatan dalam menunjukkan letak daerah pada peta.'),
        (6, 'PJOK', 88, 'Menunjukkan penguasaan yang baik dalam gerak lokomotor. Perlu penguatan dalam mengatur napas saat lari jarak sedang.'),
        (7, 'Seni dan Budaya', 85, 'Menunjukkan penguasaan yang baik dalam memadukan warna. Perlu penguatan dalam menceritakan makna karyanya.'),
        (8, 'Bahasa Inggris', 79, 'Menunjukkan penguasaan yang baik dalam menyebut benda di kelas. Perlu penguatan dalam menjawab pertanyaan sederhana.'),
        (9, 'Muatan Lokal', 83, 'Menunjukkan penguasaan yang baik dalam membaca teks pendek. Perlu penguatan dalam menulis kalimat sendiri.')], [1, 4.5, 1.5, 10], tetap=2, tinggi=1.3, ukuran=9)
    d.h('B. Kokurikuler')
    d.p('Dalam kegiatan "Detektif Hemat Energi", Adit sudah baik dalam penalaran kritis: ia mencatat pemakaian lampu kelas selama lima hari dan menarik kesimpulan dari datanya. Kerja samanya berkembang ketika membagi tugas dalam kelompok, dan masih perlu dilatih mendengarkan pendapat teman.',
        'Kegiatan yang diikuti, dimensi profil lulusan yang sudah baik, dan yang masih perlu penguatan')
    d.h('C. Ekstrakurikuler')
    d.tabel(['No', 'Kegiatan', 'Keterangan'], [(1, 'Pramuka', 'Aktif mengikuti latihan dan mampu memimpin regu saat permainan.')], [1, 5, 11], n=2)
    d.h('D. Ketidakhadiran')
    d.tabel(None, [('Sakit', '1 hari'), ('Izin', '1 hari'), ('Tanpa keterangan', '0 hari')], [5, 12], tetap=1, tinggi=0.7)
    d.h('E. Catatan wali kelas')
    d.p('Adit rajin bertanya dan berani mencoba. Ajak Adit membaca peta daerah tempat tinggal saat bepergian agar pemahamannya makin kuat.', 'Satu kekuatan dan satu saran yang bisa dilakukan di rumah')
    d.h('F. Tanggapan orang tua/wali')
    asli, d.kosong = d.kosong, True
    d.tabel(None, [('',)], [17], tinggi=2)
    d.kosong = asli
    t = d.d.add_table(rows=1, cols=3)
    t.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
    for c, a in zip(t.rows[0].cells, ('\nOrang Tua/Wali', 'Mengetahui,\nKepala Sekolah', '.............., ...............\nWali Kelas')):
        c.text = a + '\n\n\n\n(............................)'
    d.simpan('rapor-sd')


def kokurikuler(k):
    d = Dok('RENCANA KEGIATAN KOKURIKULER', k)
    d.identitas([('Sekolah', SEKOLAH), ('Kelas', 'IV'), ('Tema', 'Gaya hidup hemat energi'), ('Nama kegiatan', 'Detektif Hemat Energi'), ('Bentuk', 'Pembelajaran kolaboratif lintas disiplin ilmu'), ('Alokasi waktu', '42 JP (6 minggu x 7 JP)'), ('Tim', 'Guru kelas IV sebagai koordinator, guru PJOK, dan guru Bahasa Inggris'), ('Lokasi', 'Ruang kelas, lingkungan sekolah, dan rumah')])
    d.h('A. Dimensi profil lulusan')
    d.butir(['Penalaran Kritis', 'Kolaborasi'], 'Pilih dua atau tiga dimensi yang benar-benar dilatih dan dinilai')
    d.h('B. Tujuan pembelajaran')
    d.butir(['Murid menyimpulkan kebiasaan memakai listrik dari data yang dikumpulkan sendiri (IPAS dan Matematika).', 'Murid bekerja dalam kelompok untuk membuat dan menjalankan satu ajakan hemat energi (Bahasa Indonesia, Seni dan Budaya).'], 'Tujuan yang dapat diamati dan mata pelajaran terkait')
    d.h('C. Rancangan')
    d.tabel(None, [('Praktik pedagogis', 'Pembelajaran berbasis proyek.'), ('Lingkungan belajar', 'Murid mengamati ruang yang mereka pakai setiap hari dan menyepakati aturan bersama.'), ('Kemitraan', 'Orang tua mendampingi pencatatan di rumah. Penjaga sekolah menjadi narasumber.'), ('Pemanfaatan digital', 'Foto kegiatan oleh guru. Tidak memerlukan gawai murid.')], [5, 12], tetap=1, tinggi=1.1)
    d.h('D. Kegiatan')
    d.tabel(['Minggu', 'Kegiatan', 'Hasil', 'JP'], [
        (1, 'Mengenal masalah: berkeliling sekolah, mencari lampu dan kipas yang menyala tanpa dipakai, lalu mewawancarai penjaga sekolah.', 'Daftar temuan', 7),
        (2, 'Mencatat pemakaian lampu dan kipas kelas selama lima hari dengan turus.', 'Tabel data kelas', 7),
        (3, 'Mengolah data menjadi diagram batang dan membuat kesimpulan. Mencatat kebiasaan di rumah bersama orang tua.', 'Diagram dan kesimpulan', 7),
        (4, 'Merancang ajakan: poster, label sakelar, atau jadwal petugas hemat energi.', 'Rancangan kelompok', 7),
        (5, 'Memasang dan menjalankan ajakan, lalu mencatat lagi selama lima hari.', 'Tabel data kedua', 7),
        (6, 'Membandingkan data sebelum dan sesudah, menyampaikan hasil kepada kelas lain, dan menulis refleksi.', 'Presentasi dan refleksi', 7)], [1.8, 9.4, 4.3, 1.5], tetap=1, tinggi=1.2)
    d.h('E. Asesmen')
    d.p('Formatif: catatan pengamatan guru setiap minggu. Akhir kegiatan: penilaian kinerja dengan rubrik berikut.', 'Cara asesmen selama kegiatan dan di akhir kegiatan')
    d.tabel(['Dimensi', 'Sangat baik', 'Baik', 'Cukup', 'Kurang'], [
        ('Penalaran Kritis', 'Kesimpulan sesuai data dan disertai dua alasan', 'Kesimpulan sesuai data dan disertai satu alasan', 'Kesimpulan sesuai sebagian data', 'Belum memakai data untuk menyimpulkan'),
        ('Kolaborasi', 'Menyelesaikan tugas dan membantu teman tanpa diminta', 'Menyelesaikan tugas dan membantu saat diminta', 'Menyelesaikan tugas setelah diingatkan', 'Belum menyelesaikan tugas kelompok')], [3, 3.6, 3.6, 3.4, 3.4], n=2, tinggi=2, ukuran=9)
    d.p('Lembar penilaian', sambung=True)
    d.tabel(['No', 'Nama murid', 'Penalaran Kritis', 'Kolaborasi', 'Catatan guru'] if not k else ['No', 'Nama murid', 'Dimensi 1', 'Dimensi 2', 'Catatan guru'], [
        (1, MURID[0], 'Sangat baik', 'Baik', 'Memakai data lima hari untuk mendukung kesimpulan'),
        (2, MURID[1], 'Baik', 'Sangat baik', 'Membantu kelompok lain membaca diagram'),
        (3, MURID[5], 'Cukup', 'Baik', 'Perlu dibimbing membaca diagram batang')], [1, 4.5, 3, 3, 5.5], n=6, tinggi=0.7)
    d.h('F. Contoh deskripsi untuk rapor')
    d.p('Dalam kegiatan "Detektif Hemat Energi", Fajar sudah baik dalam kolaborasi: ia menyelesaikan tugas kelompok dan membantu teman saat diminta. Fajar masih perlu penguatan dalam penalaran kritis, terutama menarik kesimpulan dari diagram batang.', 'Nama kegiatan, dimensi yang sudah baik beserta bukti, dan dimensi yang perlu penguatan')
    d.ttd(kanan='Koordinator Kokurikuler')
    d.simpan('rencana-kokurikuler')


def inventaris(k):
    d = Dok('BUKU INVENTARIS KELAS', k, mendatar=True)
    d.identitas([('Sekolah', SEKOLAH), ('Ruang / Kelas', 'Kelas IV'), ('Tahun ajaran', TAHUN)])
    b = [('Meja murid', 'Kayu, 1 orang', 'BOS', 2022, 8, 7, 1, 0, 'Satu kaki meja goyang'), ('Kursi murid', 'Kayu', 'BOS', 2022, 8, 8, 0, 0, ''), ('Meja guru', 'Kayu, 1 laci', 'BOS', 2020, 1, 1, 0, 0, ''),
         ('Papan tulis', 'Putih, 120 x 240 cm', 'BOS', 2021, 1, 1, 0, 0, ''), ('Lemari buku', 'Kayu, 2 pintu', 'Komite', 2019, 1, 0, 1, 0, 'Engsel lepas'),
         ('Kipas angin', 'Dinding, 16 inci', 'BOS', 2023, 2, 1, 0, 1, 'Satu mati, dilaporkan 10 Agustus 2026'), ('Buku bacaan', 'Cerita anak', 'Bantuan pemerintah', 2024, 40, 36, 4, 0, 'Sampul 4 buku lepas')]
    for x in b:
        assert x[4] == sum(x[5:8]), x
    d.tabel(['No', 'Nama barang', 'Merek atau ciri', 'Asal', 'Tahun', 'Jumlah', 'Baik', 'Rusak ringan', 'Rusak berat', 'Keterangan'], [(i, *x) for i, x in enumerate(b, 1)], [1, 4, 4.5, 3, 1.7, 1.8, 1.4, 1.8, 1.8, 5], n=8, tinggi=0.7, ukuran=9)
    d.p('Jumlah harus sama dengan baik + rusak ringan + rusak berat. Periksa ulang setiap awal semester. Kode barang resmi dan nilai barang tetap mengikuti buku inventaris sekolah.')
    d.ttd()
    d.simpan('buku-inventaris-kelas')


if __name__ == '__main__':
    KELUARAN.mkdir(parents=True, exist_ok=True)
    for buat in (atp, rpp, jurnal, rapor, kokurikuler, inventaris):
        for kosong in (False, True):
            buat(kosong)
    print('selesai', len(list(KELUARAN.glob('*.docx'))), 'berkas')
