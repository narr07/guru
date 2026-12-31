"""Lampiran tahap 4: strategi dan metode. Jalankan: python scripts/lampiran/word_strategi.py"""
from docx.oxml import OxmlElement

from data import GURU, KEPALA, MURID, SEKOLAH, TAHUN
from word import Dok


def kesepakatan(k):
    d = Dok('KESEPAKATAN KELAS', k)
    d.identitas([('Sekolah', SEKOLAH), ('Kelas', 'IV'), ('Tahun ajaran', TAHUN), ('Disusun pada', 'Rabu, 15 Juli 2026'), ('Ditinjau lagi', 'Setiap awal bulan')])
    d.h('A. Nilai yang kami pegang')
    d.butir(['Saling menghargai', 'Bertanggung jawab', 'Berani mencoba'], 'Pilih dua atau tiga nilai kebajikan dari usulan murid', n=3)
    d.h('B. Yang kami lakukan')
    d.tabel(['Keadaan', 'Kesepakatan kami', 'Nilai'], [
        ('Saat teman berbicara', 'Kami mendengarkan sampai selesai, lalu mengangkat tangan.', 'Saling menghargai'), ('Saat bekerja kelompok', 'Kami membagi tugas dan menyelesaikan bagian masing-masing.', 'Bertanggung jawab'),
        ('Saat ada yang salah menjawab', 'Kami tidak menertawakan. Kami membantu mencari jawabannya.', 'Berani mencoba'), ('Setelah memakai alat', 'Kami mengembalikannya ke tempat semula.', 'Bertanggung jawab'),
        ('Saat berselisih', 'Kami berhenti, bercerita bergantian, lalu mencari jalan keluar. Bila sulit, kami memanggil guru.', 'Saling menghargai')], [4.2, 9, 3.8], n=5, tinggi=1.2)
    d.h('C. Bila kesepakatan dilanggar')
    d.p('Tindakan harus mendidik dan berhubungan dengan perbuatannya. Tidak ada hukuman fisik, ejekan, atau mempermalukan murid di depan kelas.')
    d.tabel(['Kejadian', 'Yang dilakukan'], [('Memotong pembicaraan teman', 'Meminta maaf dan memberi teman waktu untuk melanjutkan.'), ('Merusak atau mengotori barang', 'Membersihkan atau memperbaiki bersama guru.'), ('Mengejek teman', 'Mendengar perasaan teman, meminta maaf, dan menyepakati cara memperbaikinya.'), ('Terulang atau membahayakan', 'Guru berbicara dengan murid dan orang tua. Kejadian serius mengikuti prosedur sekolah.')], [6, 11], n=4, tinggi=1.1)
    d.h('D. Persetujuan')
    d.tabel(['No', 'Nama', 'Paraf', 'No', 'Nama', 'Paraf'], [(i + 1, MURID[i], '', i + 5, MURID[i + 4], '') for i in range(4)], [1, 5, 2.5, 1, 5, 2.5], n=14, tinggi=0.65)
    d.h('E. Catatan tinjauan')
    d.tabel(['Tanggal', 'Yang sudah berjalan', 'Yang diubah'], [('5 Agustus 2026', 'Alat selalu kembali ke tempatnya.', 'Ditambah tanda angkat tangan dua jari untuk izin ke kamar kecil.')], [3.5, 6.5, 7], n=3, tinggi=1)
    d.ttd()
    d.simpan('kesepakatan-kelas')


def ppi(k):
    """Enam komponen mengikuti Tabel 2.3 Panduan Program Pendidikan Individual Edisi Revisi 2026."""
    d = Dok('PROGRAM PENDIDIKAN INDIVIDUAL (PPI)', k)
    d.p('Rahasia. Simpan terkunci dan bagikan hanya kepada tim PPI. Contoh ini memakai murid rekaan.', 'Rahasia. Simpan terkunci dan bagikan hanya kepada tim PPI')
    d.h('A. Identitas murid')
    d.identitas([('Nama atau kode', 'Murid A'), ('Tanggal lahir', '12 Mei 2016'), ('Jenis kelamin', 'Laki-laki'), ('Kelas / Fase', 'IV / B'), ('Sekolah', SEKOLAH), ('Jenis hambatan', 'Kesulitan membaca, menurut hasil identifikasi sekolah'), ('Masa berlaku', f'Tahun ajaran {TAHUN}'), ('Tanggal disusun', '31 Juli 2026')])
    d.h('B. Informasi penting')
    d.tabel(None, [('Riwayat kelahiran', 'Lahir cukup bulan, menurut cerita orang tua.'), ('Kondisi kesehatan', 'Sehat. Penglihatan dan pendengaran sudah diperiksa di puskesmas, tidak ada keluhan.'), ('Hasil pemeriksaan ahli', 'Belum ada.'), ('Yang disukai', 'Menggambar, mendengarkan cerita, dan membantu teman.'), ('Yang tidak disukai', 'Diminta membaca nyaring di depan kelas tanpa persiapan.'), ('Harapan orang tua', 'Anak dapat membaca petunjuk dan buku pelajaran sendiri.')], [5, 12], tetap=1, tinggi=1.1)
    d.p('Bagian ini diisi dari wawancara orang tua dan asesmen fungsional guru pada Juli 2026. Guru tidak menetapkan diagnosis.', 'Tulis sumber informasi dan tanggalnya. Diagnosis hanya boleh ditulis dari hasil pemeriksaan tenaga ahli')
    d.h('C. Kemampuan saat ini')
    d.tabel(['Area', 'Sudah dapat', 'Perlu dikembangkan'], [
        ('Komunikasi', 'Menjelaskan pendapat dengan runtut secara lisan.', 'Menyampaikan bahwa ia memerlukan bantuan membaca.'),
        ('Sosialisasi', 'Bekerja sama dan berbagi alat dengan teman.', 'Mengambil peran selain menggambar dalam kelompok.'),
        ('Keterampilan hidup sehari-hari', 'Menyiapkan alat belajar sendiri.', 'Mengikuti jadwal tertulis tanpa diingatkan.'),
        ('Akademik', 'Memahami bacaan yang dibacakan. Membaca 20 dari 30 kata umum dengan tepat.', 'Membaca kalimat panjang. Huruf yang mirip masih sering tertukar.')], [4, 6.5, 6.5], tetap=1, tinggi=1.7)
    d.h('D. Tujuan')
    d.p('Pilih kemampuan yang paling penting lebih dulu. Area tanpa tujuan boleh dikosongkan.', sambung=True)
    d.tabel(['Area', 'Jangka panjang (1 tahun)', 'Jangka pendek (6 bulan)', 'Cara menilai'], [
        ('Komunikasi', 'Meminta bantuan atas kemauan sendiri di semua pelajaran.', 'Meminta teks dibacakan saat memerlukannya, 3 dari 4 kesempatan.', 'Catatan pengamatan'),
        ('Sosialisasi', '', '', ''),
        ('Keterampilan hidup sehari-hari', 'Mengikuti jadwal tertulis sendiri.', 'Mengikuti jadwal bergambar, 4 dari 5 hari sekolah.', 'Daftar cek harian'),
        ('Akademik', 'Membaca sendiri teks 5 kalimat dan menjawab 4 dari 5 pertanyaan.', 'Membaca 27 dari 30 kata umum dengan tepat.', 'Daftar cek setiap dua minggu')], [3.5, 5, 5, 3.5], tetap=1, tinggi=1.7)
    d.h('E. Layanan dan akomodasi')
    d.tabel(['Bagian', 'Yang diberikan'], [('Bahan', 'Huruf lebih besar dengan jarak longgar. Kata kunci diberi gambar.'), ('Cara belajar', 'Petunjuk diberikan satu per satu. Teks dibacakan bila murid meminta.'), ('Tugas dan asesmen', 'Boleh menjawab lisan. Waktu ditambah 15 menit.'), ('Tempat duduk', 'Dekat guru dan jauh dari pintu.'), ('Skema pembelajaran', 'Individual dalam kelas bersama saat latihan membaca. Klasikal berdiferensiasi untuk kegiatan lain.'), ('Jadwal bantuan', 'Kartu kata dengan guru kelas: Senin, Rabu, Jumat, 10 menit. Membaca bersama orang tua: setiap malam, 10 menit.')], [4, 13], tetap=1, tinggi=1.2)
    d.h('F. Tim PPI')
    d.p('Tim paling sedikit terdiri dari pendidik, orang tua, dan kepala sekolah. Guru pendidikan khusus (GPK) dan tenaga ahli ikut bila tersedia.')
    d.tabel(['Anggota', 'Nama', 'Tugas'], [('Guru kelas (ketua)', GURU, 'Asesmen fungsional, menyusun dan melaksanakan PPI, mencatat perkembangan'), ('Orang tua/wali', 'Orang tua Murid A', 'Memberi informasi, mendampingi di rumah, ikut mengevaluasi'), ('Kepala sekolah', KEPALA, 'Membentuk tim, memantau, dan mengevaluasi pelaksanaan'), ('GPK atau tenaga ahli', 'Belum tersedia', '-')], [4.5, 5, 7.5], tetap=1, tinggi=0.9)
    d.p('Kami sudah membaca, menyusun, dan menyepakati program ini bersama.')
    t = d.d.add_table(rows=1, cols=3)
    t.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
    for c, a in zip(t.rows[0].cells, ('\nOrang Tua/Wali', 'Mengetahui,\nKepala Sekolah', '.............., ...............\nGuru Kelas')):
        c.text = a + '\n\n\n\n(............................)'
    d.h('G. Lampiran: catatan kemajuan')
    d.d.paragraphs[-1].paragraph_format.page_break_before = True
    d.tabel(['Tanggal', 'Tujuan', 'Hasil', 'Keputusan'], [('14 Agustus 2026', 'Kata umum', '22 dari 30 kata', 'Diteruskan'), ('28 Agustus 2026', 'Kata umum', '24 dari 30 kata', 'Tambah gambar pada kata yang tertukar'), ('27 November 2026', 'Kata umum', '28 dari 30 kata', 'Lanjut ke kalimat pendek')], [3.7, 3, 4, 6.3], n=6, tinggi=0.8)
    d.h('H. Lampiran: evaluasi akhir semester')
    d.p('Dievaluasi tim bersama orang tua pada 11 Desember 2026.', 'Tanggal evaluasi dan anggota tim yang hadir')
    d.tabel(['Tujuan jangka pendek', 'Hasil', 'Tindak lanjut'], [('Meminta teks dibacakan saat memerlukannya, 3 dari 4 kesempatan', '2 dari 4. Belum tercapai', 'Dilanjutkan. Sepakati kartu tanda minta bantuan'), ('Mengikuti jadwal bergambar, 4 dari 5 hari', '4 dari 5. Tercapai', 'Ganti sebagian gambar dengan tulisan'), ('Membaca 27 dari 30 kata umum', '28 dari 30. Tercapai', 'Tujuan baru: membaca teks 3 kalimat')], [6, 4.5, 6.5], n=4, tinggi=1.1)
    d.simpan('program-pendidikan-individual')


def literasi(k):
    d = Dok('JURNAL MEMBACA DAN MENULIS MURID', k)
    d.identitas([('Nama', MURID[4]), ('Kelas', 'IV'), ('Bulan', 'Agustus 2026')])
    d.h('A. Catatan membaca')
    d.p('Membaca sendiri, membaca bersama, atau dibacakan orang lain semuanya boleh dicatat.')
    d.tabel(['Tanggal', 'Judul bacaan', 'Halaman', 'Isi menurutku', 'Kata baru'], [
        ('3 Agustus', 'Kisah Petani Cabai', '1-6', 'Pak Tani menyiram cabai pagi hari supaya airnya tidak cepat menguap.', 'menguap'), ('5 Agustus', 'Kisah Petani Cabai', '7-12', 'Harga cabai turun, lalu warga membuat sambal kemasan.', 'kemasan'),
        ('6 Agustus', 'Label kemasan biskuit', '-', 'Satu bungkus isinya 6 keping. Tanggal kedaluwarsanya tahun depan.', 'kedaluwarsa'), ('10 Agustus', 'Lampu di Desa Kami', '1-8', 'Kincir air memutar alat yang membuat listrik.', 'kincir')], [2.5, 4, 2, 6, 2.5], n=8, tinggi=1.2)
    d.h('B. Tulisanku bulan ini')
    d.p('Kincir air di dekat sawah berputar karena dorongan air. Putarannya menggerakkan alat yang menghasilkan listrik. Aku ingin melihat kincir itu dari dekat.', 'Tulis satu paragraf tentang bacaan yang paling kamu sukai')
    if k:
        d.tabel(None, [('',)], [17], tinggi=5)
    d.h('C. Cek tulisanku')
    d.tabel(['Yang diperiksa', 'Aku', 'Guru'], [(t, 'Sudah', 'Sudah') for t in ('Kalimat dimulai dengan huruf kapital', 'Kalimat diakhiri tanda baca', 'Isi kalimat saling berhubungan', 'Tulisan dapat dibaca teman')], [11, 3, 3], tetap=1, tinggi=0.75)
    d.h('D. Pesan guru dan orang tua')
    d.p('Guru: Eka sudah menjelaskan sebab putaran kincir. Berikutnya, coba tambahkan kata "lalu" atau "karena itu" agar urutannya makin jelas.', 'Guru: satu hal yang sudah baik dan satu saran')
    d.p('Orang tua: Eka membacakan label biskuit untuk adiknya.', 'Orang tua: kebiasaan membaca yang terlihat di rumah')
    d.simpan('jurnal-literasi')


def model(k):
    d = Dok('LANGKAH MODEL PEMBELAJARAN', k)
    d.p('Tiga model berikut memakai topik yang sama, yaitu energi di kelas IV, supaya bedanya mudah terlihat. Pilih satu model saja untuk satu rangkaian pelajaran.', 'Isi salah satu tabel sesuai model yang Anda pilih')
    kepala, lebar = ['Langkah', 'Yang dilakukan guru', 'Yang dilakukan murid'], [4, 6.5, 6.5]
    for judul, tujuan, b in (
        ('A. Penyelidikan (inquiry)', 'Murid menemukan bentuk energi awal dan akhir pada alat.', [
            ('1. Mengajukan pertanyaan', 'Menyalakan senter dan bertanya, "Dari mana cahayanya?"', 'Mengamati dan mengajukan pertanyaan'), ('2. Menduga', 'Meminta alasan untuk setiap dugaan', 'Menulis dugaan'),
            ('3. Mengumpulkan data', 'Menyiapkan empat pos alat', 'Mengamati dan mencatat tanda energi'), ('4. Mengolah data', 'Membimbing pengelompokan', 'Membandingkan catatan antarkelompok'), ('5. Menyimpulkan', 'Mengaitkan simpulan dengan dugaan awal', 'Menulis simpulan disertai bukti')]),
        ('B. Berbasis masalah (PBL)', 'Murid mengusulkan cara mengurangi pemakaian listrik kelas.', [
            ('1. Mengenal masalah', 'Menunjukkan foto lampu menyala di kelas kosong', 'Menyebut yang diketahui dan perlu dicari'), ('2. Mengatur kerja', 'Membagi kelompok dan tugas', 'Menyusun rencana mencari data'),
            ('3. Menyelidiki', 'Menyediakan tabel turus', 'Mencatat pemakaian lampu lima hari'), ('4. Menyajikan hasil', 'Mengatur waktu penyajian', 'Menyampaikan usulan dan datanya'), ('5. Menilai proses', 'Memandu perbandingan usulan', 'Memilih usulan yang dapat dijalankan')]),
        ('C. Berbasis projek (PjBL)', 'Murid membuat label ajakan hemat energi yang dipakai di sekolah.', [
            ('1. Pertanyaan utama', 'Bertanya, "Bagaimana mengingatkan orang mematikan lampu?"', 'Mengumpulkan gagasan'), ('2. Merancang', 'Memberi syarat: jelas, tahan lama, bahan bekas', 'Menggambar rancangan'), ('3. Menyusun jadwal', 'Memeriksa pembagian waktu', 'Menulis tugas dan tenggat'),
            ('4. Mengerjakan', 'Memantau dan memberi umpan balik', 'Membuat label'), ('5. Menguji', 'Meminta kelas lain mencoba', 'Mencatat apakah label terbaca dan dipatuhi'), ('6. Merefleksi', 'Memandu refleksi', 'Menulis perbaikan')])):
        d.h(judul)
        d.p('Tujuan: ' + tujuan, 'Tujuan pembelajaran')
        d.tabel(kepala, b, lebar, tetap=1, tinggi=1.3)
    d.h('Cara memilih')
    d.tabel(['Bila tujuannya', 'Pakai'], [('Menemukan konsep dari pengamatan', 'Penyelidikan'), ('Mencari jalan keluar dari masalah nyata', 'Berbasis masalah'), ('Menghasilkan karya yang dipakai', 'Berbasis projek')], [11, 6], tetap=2, tinggi=0.7)
    d.simpan('langkah-model-pembelajaran')


if __name__ == '__main__':
    for buat in (kesepakatan, ppi, literasi, model):
        for kosong in (False, True):
            buat(kosong)
    print('selesai')
