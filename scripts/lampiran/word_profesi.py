"""Lampiran tahap 3: PTK, portofolio, dan KKG. Jalankan: python scripts/lampiran/word_profesi.py"""
from data import GURU, SEKOLAH, TAHUN
from word import Dok

JUDUL = 'Meningkatkan Pemahaman Perubahan Energi melalui Pos Alat pada Murid Kelas IV SD Contoh Nusantara'


def rencana(k):
    d = Dok('RENCANA PENELITIAN TINDAKAN KELAS (PTK)', k)
    d.identitas([('Judul', JUDUL), ('Peneliti', GURU), ('Sekolah / Kelas', f'{SEKOLAH} / IV'), ('Mata pelajaran', 'IPAS'), ('Waktu', 'Agustus 2026')])
    d.h('A. Masalah di kelas')
    d.p('Pada asesmen awal, hanya 3 dari 8 murid dapat menyebut asal dan hasil energi pada alat sehari-hari. Dalam pelajaran sebelumnya, murid lebih banyak membaca dan mencatat daripada mengamati alat.', 'Tulis fakta yang Anda lihat beserta angkanya. Jangan menulis "murid kurang aktif" tanpa bukti')
    d.p('Dugaan penyebab: murid belum mendapat pengalaman langsung dengan alat, dan istilah energi awal serta energi akhir masih tertukar.', 'Tulis penyebab yang dapat Anda ubah sebagai guru')
    d.h('B. Rumusan masalah dan tujuan')
    d.butir(['Bagaimana pos alat diterapkan pada materi perubahan energi di kelas IV?', 'Apakah jumlah murid yang mencapai tujuan pembelajaran bertambah setelah pos alat diterapkan?'], 'Satu pertanyaan tentang prosesnya dan satu tentang hasilnya')
    d.p('Tujuan: memperbaiki cara belajar perubahan energi dan menambah jumlah murid yang mencapai tujuan pembelajaran.', 'Tujuan harus menjawab rumusan masalah')
    d.h('C. Tindakan yang dipilih')
    d.p('Pos alat adalah empat meja berisi alat berbeda. Kelompok berpindah pos, mengamati alat, lalu menulis energi awal, energi akhir, dan tandanya. Cara ini dipilih karena masalahnya terletak pada kurangnya pengamatan langsung.', 'Jelaskan tindakan dan alasan tindakan itu cocok dengan penyebabnya. Tambahkan 2 atau 3 rujukan yang benar-benar Anda baca')
    d.h('D. Rencana siklus')
    d.tabel(['Tahap', 'Siklus 1', 'Siklus 2 (disesuaikan dengan hasil siklus 1)'], [
        ('Perencanaan', 'Menyiapkan RPP, empat pos alat, lembar pengamatan, dan tugas mandiri', 'Memperbaiki bagian yang belum berhasil'),
        ('Pelaksanaan', 'Dua pertemuan (3 JP dan 2 JP)', 'Dua pertemuan'),
        ('Pengamatan', 'Teman sejawat mengisi lembar observasi; guru memeriksa tugas', 'Cara sama agar hasilnya dapat dibandingkan'),
        ('Refleksi', 'Membahas data bersama teman sejawat', 'Menyimpulkan dan memutuskan tindak lanjut')], [3, 7, 7], tetap=1, tinggi=1.5)
    d.h('E. Data dan ukuran keberhasilan')
    d.tabel(['Data', 'Cara mengumpulkan', 'Ukuran berhasil'], [
        ('Ketercapaian tujuan', 'Tugas mandiri dan rubrik', 'Minimal 80% murid mencapai tujuan'),
        ('Proses belajar', 'Lembar observasi teman sejawat', 'Semua kelompok menyelesaikan empat pos'),
        ('Pendapat murid', 'Tiga pertanyaan lisan setelah belajar', 'Dipakai untuk memperbaiki siklus berikutnya')], [4.5, 6.5, 6], n=3, tinggi=1.1)
    d.h('F. Jadwal dan izin')
    d.tabel(['Minggu', 'Kegiatan'], [(1, 'Asesmen awal, izin kepala sekolah, dan pemberitahuan kepada orang tua'), (2, 'Siklus 1 dan refleksi'), (3, 'Siklus 2 dan refleksi'), (4, 'Mengolah data dan menulis laporan')], [3, 14], tetap=1, tinggi=0.9)
    d.p('Nama murid diganti dengan kode di laporan. Foto wajah murid hanya dipakai dengan izin tertulis orang tua.')
    d.ttd(kanan='Peneliti')
    d.simpan('rencana-ptk')


def laporan(k):
    d = Dok('LAPORAN PENELITIAN TINDAKAN KELAS (PTK)', k)
    d.p('CONTOH FORMAT. Semua data di dokumen ini adalah simulasi untuk menunjukkan cara menulis, bukan hasil penelitian. Jangan menyalin angkanya ke laporan Anda.', 'Tulis hanya data yang benar-benar Anda kumpulkan di kelas')
    d.identitas([('Judul', JUDUL), ('Peneliti', GURU), ('Sekolah / Kelas', f'{SEKOLAH} / IV (8 murid)'), ('Waktu', 'Agustus 2026')])
    d.h('Abstrak')
    d.p('Penelitian ini memperbaiki pembelajaran perubahan energi di kelas IV melalui pos alat. Penelitian dilakukan dalam dua siklus dengan 8 murid. Data berasal dari tugas mandiri dan lembar observasi. Murid yang mencapai tujuan bertambah dari 3 orang sebelum tindakan menjadi 5 orang pada siklus 1 dan 7 orang pada siklus 2. Perbaikan yang paling membantu adalah kartu berurutan "energi awal, alat, energi akhir".', 'Masalah, tindakan, subjek, cara mengumpulkan data, hasil, dan simpulan dalam 150-200 kata')
    d.h('Bab I. Pendahuluan')
    d.butir(['Latar belakang: fakta di kelas beserta angkanya.', 'Rumusan masalah dan tujuan.', 'Manfaat bagi murid, guru, dan sekolah.'], 'Latar belakang, rumusan masalah, tujuan, dan manfaat', n=3)
    d.h('Bab II. Kajian Pustaka')
    d.butir(['Konsep perubahan energi dan kesulitan yang sering dialami murid.', 'Dasar pemilihan pengamatan langsung.', 'Hasil penelitian lain yang serupa dan perbedaannya.'], 'Teori dan penelitian yang benar-benar Anda baca, lengkap dengan sumbernya', n=3)
    d.h('Bab III. Metode')
    d.butir(['Subjek dan tempat: 8 murid kelas IV.', 'Langkah setiap siklus: perencanaan, pelaksanaan, pengamatan, dan refleksi.', 'Instrumen: rubrik tugas mandiri dan lembar observasi.', 'Ukuran keberhasilan: minimal 80% murid mencapai tujuan.'], 'Subjek, langkah, instrumen, dan ukuran keberhasilan', n=4)
    d.h('Bab IV. Hasil dan Pembahasan')
    data = [('Sebelum tindakan', 3), ('Siklus 1', 5), ('Siklus 2', 7)]
    d.tabel(['Tahap', 'Mencapai tujuan', 'Belum mencapai', 'Persentase'], [(t, n, 8 - n, f'{n / 8 * 100:.1f}%'.replace('.', ',')) for t, n in data], [6, 3.7, 3.7, 3.6], tetap=1, tinggi=0.8)
    d.p('Siklus 1. Semua kelompok menyelesaikan empat pos, tetapi tiga murid masih menukar energi awal dan akhir. Waktu berpindah pos juga lebih lama dari rencana. Pada siklus 2, guru menambah kartu berurutan dan memberi tanda waktu.', 'Ceritakan apa yang terjadi pada siklus 1, buktinya, dan perbaikan yang dipilih')
    d.p('Siklus 2. Tujuh dari 8 murid mencapai tujuan (87,5%), sehingga ukuran keberhasilan terpenuhi. Satu murid masih memerlukan bantuan dan dibimbing dengan dua alat.', 'Ceritakan hasil siklus 2 dan bandingkan dengan ukuran keberhasilan')
    d.p('Pembahasan. Kelasnya kecil dan tidak ada kelas pembanding, jadi hasil ini hanya berlaku untuk kelas tersebut. Peningkatan juga dapat dipengaruhi oleh pengulangan materi.', 'Hubungkan hasil dengan teori dan akui keterbatasannya')
    d.h('Bab V. Simpulan dan Saran')
    d.p('Pos alat dengan kartu berurutan membantu lebih banyak murid mencapai tujuan. Guru yang ingin mencobanya disarankan menyiapkan tanda waktu dan memulai dengan dua pos.', 'Jawab rumusan masalah, lalu beri saran yang dapat dilakukan')
    d.h('Daftar pustaka dan lampiran')
    d.p('Lampirkan RPP, instrumen, contoh hasil kerja murid tanpa nama, lembar observasi yang sudah diisi, dan surat izin. Tulis daftar pustaka hanya untuk sumber yang dikutip.')
    d.simpan('laporan-ptk')


def portofolio(k):
    d = Dok('PORTOFOLIO GURU', k)
    d.h('A. Profil')
    d.identitas([('Nama', GURU), ('Jabatan', 'Guru kelas IV'), ('Sekolah', SEKOLAH), ('Pendidikan', 'S-1 PGSD'), ('Sertifikat pendidik', 'Ada, tahun 2020'), ('Periode portofolio', TAHUN)])
    d.h('B. Ringkasan')
    d.p('Fokus saya tahun ini adalah membuat murid lebih banyak mengamati dan menjelaskan. Portofolio ini memuat enam bukti yang paling menunjukkan perubahan itu.', 'Satu paragraf tentang fokus Anda dan alasan memilih bukti di bawah')
    d.h('C. Daftar bukti')
    d.tabel(['No', 'Kelompok', 'Bukti', 'Tahun', 'Lokasi berkas'], [
        (1, 'Kualifikasi', 'Ijazah S-1 dan sertifikat pendidik', '2015, 2020', 'Folder 1'), (2, 'Riwayat tugas', 'SK pembagian tugas mengajar', '2026', 'Folder 2'),
        (3, 'Hasil penilaian kinerja', 'Evaluasi kinerja tahunan', '2025', 'Folder 3'), (4, 'Pengembangan kompetensi', 'Sertifikat pelatihan pembelajaran mendalam', '2026', 'Folder 4'),
        (5, 'Praktik mengajar', 'RPP perubahan energi, lembar pengamatan, dan hasil kerja murid tanpa nama', '2026', 'Folder 5'), (6, 'Berbagi', 'Notula KKG saat menjadi pemateri', '2026', 'Folder 6')], [1, 3.8, 7, 2.4, 2.8], n=10, tinggi=0.8)
    d.h('D. Cerita di balik bukti')
    d.p('Pilih dua atau tiga bukti saja. Bagian ini membedakan portofolio dari sekadar kumpulan sertifikat.')
    d.tabel(None, [('Bukti', 'RPP perubahan energi dan hasil kerja murid'), ('Keadaan awal', 'Banyak murid menukar energi awal dan akhir.'), ('Yang saya lakukan', 'Mengganti catatan di papan dengan empat pos alat dan kartu berurutan.'), ('Yang berubah', 'Murid dapat menunjuk tanda perubahan pada alat, bukan hanya menghafal istilah.'), ('Yang akan saya perbaiki', 'Memberi waktu lebih lama untuk murid menjelaskan dengan kalimatnya sendiri.')], [5, 12], tetap=1, tinggi=1.3)
    d.h('E. Rencana belajar berikutnya')
    d.tabel(['Kompetensi', 'Kegiatan', 'Waktu', 'Bukti'], [('Memberi umpan balik yang jelas', 'Saling mengamati kelas dengan teman sejawat', 'Januari-Maret 2027', 'Catatan pengamatan')], [4.5, 6, 3.5, 3], n=3, tinggi=1)
    d.p('Sebelum membagikan portofolio secara daring, tutup NIP, NIK, alamat, nomor telepon, serta nama dan wajah murid.')
    d.simpan('portofolio-guru')


def kkg(k):
    d = Dok('BERKAS KEGIATAN KKG / KOMUNITAS BELAJAR', k)
    d.identitas([('Nama kelompok', 'KKG Gugus Contoh'), ('Hari, tanggal', 'Sabtu, 15 Agustus 2026'), ('Waktu dan tempat', f'09.00-11.00, {SEKOLAH}'), ('Topik', 'Membaca hasil asesmen awal IPAS kelas IV'), ('Pemandu / Notulis', 'Guru A / Guru B')])
    d.h('A. Agenda')
    d.tabel(['Waktu', 'Kegiatan', 'Hasil'], [
        ('10 menit', 'Meninjau tindak lanjut pertemuan sebelumnya', 'Daftar yang sudah dan belum dilakukan'), ('25 menit', 'Setiap guru menunjukkan satu data atau hasil kerja murid', 'Satu masalah yang dipilih bersama'),
        ('45 menit', 'Merancang satu kegiatan untuk masalah itu', 'Rancangan yang siap dicoba'), ('25 menit', 'Mencoba kegiatan dengan guru sebagai murid', 'Perbaikan rancangan'), ('15 menit', 'Refleksi dan pembagian tugas', 'Rencana tindak lanjut')], [3, 8.5, 5.5], n=5, tinggi=0.9)
    d.h('B. Daftar hadir')
    d.tabel(['No', 'Nama', 'Asal sekolah', 'Tanda tangan'], [(1, 'Guru A', SEKOLAH, ''), (2, 'Guru B', 'SD Contoh Bahari', ''), (3, 'Guru C', 'SD Contoh Pertiwi', '')], [1, 6, 5.5, 4.5], n=12, tinggi=0.75)
    d.h('C. Notula')
    d.tabel(None, [('Masalah yang dibahas', 'Murid menukar energi awal dan energi akhir pada tiga sekolah.'), ('Pendapat utama', 'Istilah diperkenalkan sebelum murid mengamati alat. Guru C menunjukkan kartu bergambar yang membantu di kelasnya.'), ('Keputusan', 'Mencoba empat pos alat dengan kartu berurutan pada minggu berikutnya.')], [5, 12], tetap=1, tinggi=2)
    d.h('D. Tindak lanjut')
    d.tabel(['Yang dilakukan', 'Penanggung jawab', 'Batas waktu', 'Bukti'], [('Membuat dan membagikan kartu bergambar', 'Guru C', '20 Agustus 2026', 'Berkas kartu'), ('Mencoba pos alat di kelas', 'Semua peserta', '29 Agustus 2026', 'Hasil tugas murid tanpa nama')], [6.5, 3.8, 3.5, 3.2], n=4, tinggi=1)
    d.h('E. Refleksi peserta')
    d.butir(['Yang akan saya coba di kelas: pos alat dengan dua kelompok.', 'Yang masih saya tanyakan: bagaimana bila alatnya terbatas?'], 'Yang akan dicoba dan yang masih ditanyakan')
    d.ttd(kiri='Ketua KKG', kanan='Notulis')
    d.simpan('berkas-kegiatan-kkg')


if __name__ == '__main__':
    for buat in (rencana, laporan, portofolio, kkg):
        for kosong in (False, True):
            buat(kosong)
    print('selesai')
