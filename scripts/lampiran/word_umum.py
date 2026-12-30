"""Lampiran tahap 6: orang tua, persiapan kelas, media, dan waktu kerja. Jalankan: python scripts/lampiran/word_umum.py"""
from data import GURU, MURID, SEKOLAH, TAHUN
from word import Dok


def surat(k):
    isi = [
        ('UNDANGAN PERTEMUAN ORANG TUA', 'Kami mengundang Bapak/Ibu untuk hadir dalam pertemuan orang tua murid kelas IV.', [('Hari, tanggal', 'Sabtu, 18 Juli 2026'), ('Waktu', '09.00-10.30'), ('Tempat', 'Ruang kelas IV'), ('Pembahasan', 'Rencana belajar semester 1 dan kesepakatan komunikasi')], 'Bila berhalangan, Bapak/Ibu dapat menghubungi guru kelas untuk menentukan waktu lain.', 'Wali Kelas IV'),
        ('PEMBERITAHUAN KEGIATAN DI LUAR KELAS', 'Murid kelas IV akan mengamati bentang alam di sekitar sekolah sebagai bagian dari pelajaran IPAS.', [('Hari, tanggal', 'Rabu, 14 Oktober 2026'), ('Waktu', '08.00-10.00'), ('Tempat', 'Kebun dan sungai dekat sekolah'), ('Pendamping', 'Guru kelas dan dua orang tua murid'), ('Yang dibawa', 'Topi, air minum, dan alat tulis')], 'Beri tahu guru bila anak memiliki alergi atau keadaan kesehatan yang perlu diperhatikan. Kegiatan ini tidak memungut biaya.', 'Wali Kelas IV'),
        ('UNDANGAN BERTEMU SECARA PRIBADI', f'Kami ingin berbincang dengan Bapak/Ibu tentang cara membantu {MURID[5]} belajar membaca data.', [('Pilihan waktu', 'Selasa, 22 September 2026, pukul 13.00 atau 14.00'), ('Tempat', 'Ruang guru')], 'Pertemuan ini bertujuan mencari bantuan yang cocok, bukan membicarakan hukuman. Isi pembicaraan akan dijaga kerahasiaannya.', 'Wali Kelas IV')]
    d = Dok('SURAT UNTUK ORANG TUA', k)
    d.p('Tiga surat dalam satu berkas: undangan pertemuan, pemberitahuan kegiatan, dan undangan bertemu secara pribadi. Pakai kop surat dan nomor surat sekolah Anda.')
    for i, (judul, buka, rinci, tutup, ttd) in enumerate(isi):
        if i:
            d.d.add_page_break()
        d.h(judul)
        d.p('Nomor: .... / .... / 2026', 'Nomor surat sekolah')
        d.p('Yth. Bapak/Ibu Orang Tua/Wali Murid', 'Yth. nama penerima')
        d.p('Dengan hormat,')
        d.p(buka, 'Tulis tujuan surat dalam satu kalimat')
        d.tabel(None, rinci, [5, 12], tetap=1, tinggi=0.9)
        d.p(tutup, 'Hal yang perlu diperhatikan atau dijawab orang tua')
        d.p('Terima kasih atas perhatian dan kerja sama Bapak/Ibu.')
        d.ttd(kanan=ttd)
    d.simpan('surat-untuk-orang-tua')


def izin(k):
    d = Dok('PERSETUJUAN FOTO DAN KARYA MURID', k)
    d.identitas([('Sekolah', SEKOLAH), ('Nama murid', MURID[1]), ('Kelas', 'IV'), ('Berlaku', f'Tahun ajaran {TAHUN}'), ('Nama orang tua/wali', 'Orang tua Bella')])
    d.p('Sekolah mendokumentasikan kegiatan belajar. Bapak/Ibu bebas memilih setiap pemakaian di bawah. Pilihan "tidak" tidak memengaruhi nilai atau layanan untuk anak.')
    d.h('Pilihan orang tua/wali')
    d.tabel(['Pemakaian', 'Setuju', 'Tidak'], [('Dokumentasi yang disimpan di sekolah', 'v', ''), ('Dinding kelas atau pameran sekolah', 'v', ''), ('Grup orang tua kelas', 'v', ''), ('Situs atau media sosial resmi sekolah, wajah terlihat', '', 'v'), ('Situs atau media sosial resmi sekolah, wajah tidak terlihat', 'v', ''), ('Karya murid tanpa nama', 'v', '')], [11, 3, 3], tetap=1, tinggi=0.8)
    d.h('Yang dijaga sekolah')
    asli, d.kosong = d.kosong, False
    d.butir(['Nama lengkap, alamat, dan nomor identitas anak tidak dicantumkan bersama foto.', 'Foto tidak dipakai untuk iklan atau diberikan kepada pihak lain tanpa izin baru.', 'Orang tua dapat mencabut persetujuan kapan saja. Sekolah berhenti memakai foto itu dan menghapus unggahan yang dikelolanya.', 'Anak boleh menolak difoto walaupun orang tua sudah setuju.'], '')
    d.kosong = asli
    d.h('Permintaan khusus')
    d.p('Hubungi kami sebelum memakai foto anak dari dekat.', 'Tulis permintaan orang tua bila ada')
    d.ttd(kiri='Kepala Sekolah', kanan='Orang Tua/Wali')
    d.simpan('persetujuan-foto-murid')


def pertemuan(k):
    d = Dok('CATATAN PERTEMUAN DENGAN ORANG TUA', k)
    d.p('Rahasia. Simpan di tempat terkunci dan tulis hanya hal yang diperlukan untuk membantu murid.')
    d.identitas([('Nama murid / Kelas', f'{MURID[5]} / IV'), ('Hari, tanggal', 'Selasa, 22 September 2026'), ('Yang hadir', 'Orang tua dan guru kelas'), ('Tujuan', 'Mencari cara membantu membaca diagram')])
    d.h('A. Hal baik tentang murid')
    d.p('Fajar aktif saat percobaan dan sering membantu teman menyiapkan alat.', 'Mulai dengan satu contoh nyata')
    d.h('B. Yang dibahas')
    d.tabel(None, [('Fakta dari sekolah', 'Pada dua tugas terakhir, Fajar tepat membaca 2 dari 5 data pada diagram.'), ('Cerita orang tua', 'Di rumah Fajar cepat lelah bila tulisan terlalu kecil.'), ('Pendapat murid', 'Fajar lebih mudah memahami diagram yang ditempel besar di papan.')], [5, 12], tetap=1, tinggi=1.2)
    d.h('C. Kesepakatan')
    d.tabel(['Yang dilakukan', 'Oleh', 'Mulai', 'Ditinjau'], [('Memberi diagram dengan huruf lebih besar', 'Guru', '23 September', '6 Oktober'), ('Memeriksakan penglihatan ke puskesmas', 'Orang tua', 'Minggu ini', '6 Oktober'), ('Membaca satu diagram bersama, 5 menit', 'Orang tua dan Fajar', '23 September', '6 Oktober')], [7.5, 3.8, 2.9, 2.8], n=4, tinggi=0.8)
    d.h('D. Tindak lanjut')
    d.p('Guru akan mengirim kabar singkat pada 6 Oktober 2026.', 'Cara dan tanggal memberi kabar berikutnya')
    d.ttd(kiri='Orang Tua/Wali', kanan='Guru Kelas')
    d.simpan('catatan-pertemuan-orang-tua')


def periksa(k):
    d = Dok('DAFTAR PERIKSA AWAL TAHUN AJARAN', k)
    d.identitas([('Sekolah', SEKOLAH), ('Kelas', 'IV'), ('Guru', GURU), ('Tahun ajaran', TAHUN)])
    for judul, daftar in (
        ('Dua minggu sebelum masuk', ['Meja dan kursi cukup serta aman', 'Lampu, stopkontak, dan ventilasi diperiksa', 'Daftar murid diterima dari operator', 'Keadaan kesehatan dan kebutuhan khusus dicatat secara rahasia', 'Buku guru dan buku murid tersedia', 'Kalender, jadwal, Prota, dan Promes dibaca atau disusun']),
        ('Minggu pertama', ['Murid disambut dan nama panggilannya dicatat', 'Kesepakatan kelas disusun bersama', 'Asesmen awal dilakukan tanpa nilai', 'Jalur evakuasi dan toilet dikenalkan', 'Kontak darurat orang tua diperiksa', 'Jadwal piket disepakati']),
        ('Bulan pertama', ['Hasil asesmen awal dipakai untuk mengatur bantuan', 'Pertemuan orang tua dilaksanakan', 'Persetujuan foto dikumpulkan', 'RPP dua minggu berikutnya siap', 'Jurnal, daftar hadir, dan nilai terisi', 'Kesepakatan kelas ditinjau'])):
        d.h(judul)
        d.tabel(['Yang diperiksa', 'Selesai', 'Catatan'], [(t, 'v', '') for t in daftar], [9.5, 2, 5.5], tetap=1, tinggi=0.65)
    d.simpan('daftar-periksa-awal-tahun')


def video(k):
    d = Dok('NASKAH VIDEO PEMBELAJARAN', k)
    d.identitas([('Judul', 'Dari Baterai Menjadi Cahaya'), ('Mata pelajaran / Kelas', 'IPAS / IV'), ('Tujuan', 'Murid menyebut energi awal dan akhir pada senter'), ('Durasi', '3 menit'), ('Bahan', 'Senter, baterai, dan meja dekat jendela')])
    d.h('A. Papan cerita')
    d.tabel(['Waktu', 'Gambar', 'Suara', 'Teks di layar'], [
        ('0.00-0.20', 'Tangan menyalakan senter', 'Dari mana cahaya senter berasal? Coba tebak dulu.', 'Dari mana cahayanya?'), ('0.20-0.35', 'Layar diam', 'Hentikan video. Tulis dugaanmu.', 'Jeda: tulis dugaanmu'),
        ('0.35-1.20', 'Senter dibuka, baterai terlihat', 'Baterai menyimpan energi kimia. Saat senter dinyalakan, energi itu berubah menjadi energi listrik.', 'Energi kimia > energi listrik'), ('1.20-1.55', 'Lampu senter dari dekat', 'Di lampu, energi listrik berubah menjadi cahaya. Lampu juga dapat terasa hangat.', 'Energi listrik > cahaya dan panas'),
        ('1.55-2.35', 'Kipas dan radio', 'Sekarang giliranmu. Apa energi akhir pada kipas? Bagaimana dengan radio?', 'Kipas: ...?  Radio: ...?'), ('2.35-3.00', 'Senter dimatikan', 'Tulis satu alat di rumahmu dan perubahan energinya.', 'Tugas: satu alat di rumah')], [2.4, 4.2, 6.6, 3.8], n=6, tinggi=1.7)
    d.h('B. Periksa sebelum dibagikan')
    d.tabel(['Yang diperiksa', 'Sudah'], [(t, 'v') for t in ('Isi sesuai buku dan tujuan pembelajaran', 'Suara jelas tanpa bising', 'Tulisan terbaca di layar ponsel', 'Gambar dan musik boleh dipakai', 'Tidak ada wajah, nama, atau suara murid tanpa izin', 'Ukuran berkas ringan untuk kuota orang tua')], [14, 3], tetap=1, tinggi=0.65)
    d.simpan('naskah-video-pembelajaran')


def mingguan(k):
    d = Dok('RENCANA KERJA MINGGUAN GURU', k)
    d.identitas([('Nama', GURU), ('Minggu', '10-14 Agustus 2026'), ('Satu hal terpenting', 'Memberi umpan balik tugas energi')])
    d.h('A. Pekerjaan minggu ini')
    d.tabel(['Pekerjaan', 'Batas waktu', 'Perkiraan', 'Selesai'], [('Memeriksa 8 tugas energi', 'Selasa', '40 menit', 'v'), ('RPP gaya', 'Rabu', '60 menit', 'v'), ('Mengisi jurnal', 'Setiap hari', '10 menit', 'v'), ('Mengirim kabar baik kepada 2 orang tua', 'Jumat', '10 menit', '')], [8, 3.3, 3.2, 2.5], n=6, tinggi=0.7)
    d.h('B. Waktu khusus setelah mengajar')
    d.tabel(['Hari', 'Pekerjaan yang dikelompokkan', 'Jam berhenti'], [('Senin', 'Menyiapkan alat dan bahan', '14.30'), ('Selasa', 'Memeriksa tugas', '14.30'), ('Rabu', 'Menyusun RPP', '15.00'), ('Kamis', 'Belajar bersama guru lain', '14.30'), ('Jumat', 'Merapikan nilai dan arsip', '11.00')], [3, 10.5, 3.5], tetap=1, tinggi=0.7)
    d.h('C. Tunda, bagi, atau hentikan')
    d.p('Hiasan kelas ditunda sampai minggu depan. Lembar latihan pecahan dibuat bersama guru kelas IV lain.', 'Tulis pekerjaan yang tidak harus Anda kerjakan sendiri minggu ini')
    d.h('D. Menjaga diri')
    d.tabel(None, [('Istirahat', 'Makan siang tanpa memeriksa tugas'), ('Di luar sekolah', 'Jalan sore Rabu dan Sabtu'), ('Yang dapat kuhubungi', 'Rekan guru dan keluarga')], [5, 12], tetap=1, tinggi=0.9)
    d.h('E. Akhir minggu')
    d.p('Yang berjalan baik: tugas selesai diperiksa di sekolah. Yang diubah: jadwal RPP dipindah ke Selasa.', 'Satu hal yang berjalan baik dan satu hal yang diubah')
    d.simpan('rencana-kerja-mingguan')


if __name__ == '__main__':
    for buat in (surat, izin, pertemuan, periksa, video, mingguan):
        for kosong in (False, True):
            buat(kosong)
    print('selesai')
