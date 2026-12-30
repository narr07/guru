"""Lampiran tahap 2: asesmen dan kokurikuler. Jalankan: python scripts/lampiran/word_asesmen.py"""
from data import MURID, SEKOLAH, TAHUN
from word import TITIK, Dok

ID = [('Sekolah', SEKOLAH), ('Mata pelajaran', 'IPAS'), ('Kelas / Semester', 'IV / 1')]


def kisi(k):
    d = Dok('KISI-KISI DAN SOAL ASESMEN SUMATIF', k)
    d.identitas(ID + [('Lingkup materi', 'Energi dan gaya'), ('Waktu', '2 JP (70 menit)')])
    d.h('A. Kisi-kisi')
    b = [('4.1', 'Menentukan urutan perubahan energi pada senter', 'Memahami', 'PG', 1, 1), ('4.1', 'Memilih alat yang mengubah energi listrik menjadi gerak', 'Memahami', 'PG', 2, 1),
         ('4.2', 'Menentukan energi yang dimanfaatkan saat menjemur pakaian', 'Mengaplikasi', 'PG', 3, 1), ('4.3', 'Menentukan gaya yang bekerja pada rem sepeda', 'Mengaplikasi', 'PG', 4, 1),
         ('4.3', 'Menentukan gaya yang membuat benda jatuh', 'Memahami', 'PG', 5, 1), ('4.4', 'Menyimpulkan data percobaan dorongan', 'Menalar', 'PG', 6, 1),
         ('4.3', 'Menyebutkan gaya pada penjepit jemuran', 'Mengaplikasi', 'Isian', 7, 2), ('4.4', 'Menyebutkan pengaruh gaya pada plastisin', 'Memahami', 'Isian', 8, 2),
         ('4.2', 'Menjelaskan perubahan energi dan manfaatnya pada dua alat rumah tangga', 'Mengaplikasi', 'Uraian', 9, 4), ('4.4', 'Merancang percobaan tentang permukaan dan jarak', 'Menalar', 'Uraian', 10, 6)]
    assert sum(x[5] for x in b) == 20
    d.tabel(['No. TP', 'Indikator soal', 'Tingkat berpikir', 'Bentuk', 'No. soal', 'Skor'], b, [1.6, 7.2, 3, 1.9, 1.7, 1.6], n=10, tinggi=0.8, ukuran=9)
    d.p('Jumlah skor 20. Nilai = jumlah skor : 20 x 100.', 'Jumlahkan skor. Nilai = jumlah skor : skor maksimum x 100')
    d.d.add_page_break()
    d.h('B. Soal')
    if k:
        d.p('', 'Tulis soal sesuai kisi-kisi. Pakai kalimat pendek dan satu pertanyaan per soal')
        for i in range(1, 5):
            d.p(f'{i}. {TITIK * 2}')
            d.p('    A. ....................    B. ....................    C. ....................    D. ....................')
    else:
        d.p('Pilih jawaban yang paling tepat.', sambung=True)
        for i, (q, *o) in enumerate([
            ('Urutan perubahan energi pada senter baterai yang menyala adalah ....', 'kimia, listrik, cahaya', 'cahaya, listrik, kimia', 'gerak, listrik, cahaya', 'listrik, kimia, bunyi'),
            ('Alat yang mengubah energi listrik terutama menjadi gerak adalah ....', 'lampu', 'setrika', 'kipas angin', 'penanak nasi'),
            ('Dian menjemur pakaian di halaman supaya cepat kering. Energi yang terutama ia manfaatkan adalah ....', 'kimia baterai', 'panas matahari', 'cahaya lampu', 'listrik'),
            ('Sepeda melambat ketika karet rem menekan roda. Gaya yang memperlambat roda adalah gaya ....', 'magnet', 'pegas', 'gravitasi', 'gesek'),
            ('Buah kelapa yang lepas dari tangkainya jatuh ke tanah karena gaya ....', 'gravitasi', 'magnet', 'pegas', 'otot'),
            ('Mobil mainan didorong tiga kali di lantai yang sama. Dorongan pelan menghasilkan jarak 40 cm, sedang 80 cm, dan kuat 130 cm. Kesimpulan yang tepat adalah ....', 'jarak mobil selalu sama', 'makin kuat dorongan, makin jauh mobil bergerak', 'dorongan tidak memengaruhi mobil', 'makin kuat dorongan, makin dekat mobil bergerak')], 1):
            d.p(f'{i}. {q}', sambung=True)
            for h, x in zip('ABCD', o):
                d.p(f'      {h}. {x}', sambung=h != 'D')
        d.p('Isi titik-titik dengan jawaban yang tepat.', sambung=True)
        d.p('7. Penjepit jemuran menutup kembali setelah dilepas karena ada gaya ....')
        d.p('8. Plastisin ditekan hingga pipih. Peristiwa ini menunjukkan bahwa gaya dapat mengubah .... benda.')
        d.p('Jawab dengan kalimat yang jelas.', sambung=True)
        d.p('9. Di rumah Lani ada kipas angin dan penanak nasi listrik. Jelaskan perubahan energi pada kedua alat itu dan manfaatnya bagi keluarga Lani.')
        d.p('10. Kamu ingin mengetahui apakah mobil mainan bergerak lebih jauh di lantai licin atau di atas karpet. Tulis alat, langkah percobaan, dugaanmu, dan alasannya.')
    d.d.add_page_break()
    d.h('C. Kunci dan pedoman penskoran')
    d.tabel(['No.', 'Jawaban', 'Skor'], [('1-6', '1 A, 2 C, 3 B, 4 D, 5 A, 6 B', '1 setiap soal'), (7, 'Pegas', 2), (8, 'Bentuk', 2),
        (9, 'Kipas angin: listrik menjadi gerak (1), udara terasa sejuk (1). Penanak nasi: listrik menjadi panas (1), beras menjadi nasi (1).', 4),
        (10, 'Menulis alat (1); memakai dua permukaan berbeda (1); menjaga dorongan tetap sama (1); mengukur jarak (1); menulis dugaan (1); memberi alasan dengan gaya gesek (1). Dugaan yang ternyata keliru tetap mendapat skor bila alasannya jelas.', 6)], [1.5, 13, 2.5], n=5)
    d.h('D. Analisis hasil')
    d.p('Periksa hasil per tujuan pembelajaran, bukan hanya nilai akhir. Bila banyak murid keliru pada nomor yang sama, ajarkan kembali bagian itu. Skor tiap tujuan pada contoh ini: TP 4.1 = 2, TP 4.2 = 5, TP 4.3 = 4, TP 4.4 = 9.', 'Hitung skor setiap tujuan pembelajaran dan catat bagian yang perlu diajarkan kembali')
    d.simpan('kisi-kisi-dan-soal')


def kktp(k):
    d = Dok('KRITERIA KETERCAPAIAN TUJUAN PEMBELAJARAN (KKTP)', k)
    d.identitas(ID + [('Tujuan pembelajaran', '4.1 Menjelaskan perubahan bentuk energi pada alat sehari-hari dari hasil pengamatan'), ('Bukti yang dinilai', 'Lembar pengamatan dan tugas mandiri')])
    d.p('Pilih satu cara yang paling sesuai. Guru tidak perlu memakai semuanya sekaligus.')
    kr = ['Menyebut energi awal dan akhir pada 4 alat', 'Menulis tanda perubahan yang sesuai', 'Menjelaskan perubahan dengan kalimat sendiri', 'Melengkapi lembar pengamatan']
    d.h('Cara 1: deskripsi kriteria')
    d.p(f'Contoh untuk {MURID[0]}:', 'Nama murid', sambung=True)
    d.tabel(['Kriteria', 'Tercapai', 'Belum tercapai'], [(kr[0], 'Ya', ''), (kr[1], 'Ya', ''), (kr[2], '', 'Ya'), (kr[3], 'Ya', '')], [10, 3.5, 3.5], tinggi=0.8)
    d.p('Batas yang disepakati: minimal 3 dari 4 kriteria tercapai. Kesimpulan: Adit sudah mencapai tujuan dan dilatih menjelaskan dengan kalimatnya sendiri.', 'Tulis batas yang disepakati dan kesimpulannya')
    d.h('Cara 2: rubrik')
    d.tabel(['Aspek', 'Baru berkembang', 'Layak', 'Cakap', 'Mahir'], [
        ('Perubahan energi', 'Menyebut energi pada 0 atau 1 alat', 'Tepat pada 2 alat', 'Tepat pada 3 alat', 'Tepat pada 4 alat'),
        ('Bukti pengamatan', 'Belum menulis tanda', 'Menulis tanda, sebagian sesuai', 'Tanda sesuai dengan energinya', 'Tanda sesuai dan dijelaskan alasannya')], [3, 3.5, 3.5, 3.5, 3.5], n=3, tinggi=1.8, ukuran=9)
    d.p('Batas yang disepakati: kedua aspek minimal pada tahap cakap.', 'Tulis tahap minimal untuk setiap aspek')
    d.h('Cara 3: interval nilai')
    d.p('Setiap kriteria pada Cara 1 diberi skor 1 sampai 4. Nilai = jumlah skor : 16 x 100.', 'Nilai = jumlah skor : (jumlah kriteria x skor tertinggi) x 100', sambung=True)
    b = []
    for i, s in ((0, (4, 4, 3, 4)), (2, (3, 2, 3, 3)), (5, (2, 2, 1, 2))):
        n = int(sum(s) / 16 * 100 + 0.5)
        b.append((MURID[i], *s, sum(s), n, 'Pengayaan' if n > 80 else 'Lanjut' if n > 60 else 'Pelajari kembali kriteria yang belum tercapai'))
    d.tabel(['Nama murid', 'K1', 'K2', 'K3', 'K4', 'Jumlah', 'Nilai', 'Tindak lanjut'], b, [4.2, 1.1, 1.1, 1.1, 1.1, 1.7, 1.5, 5.2], n=5, tinggi=0.8)
    asli, d.kosong = d.kosong, False
    d.tabel(['Interval', 'Arti dan tindak lanjut'], [('0-20', 'Belum mencapai tujuan; pelajari kembali semua kriteria'), ('21-40', 'Belum mencapai tujuan; pelajari kembali sebagian besar kriteria'), ('41-60', 'Hampir mencapai; pelajari kembali kriteria yang diperlukan'), ('61-80', 'Sudah mencapai tujuan'), ('81-100', 'Sudah mencapai tujuan; beri pengayaan')], [3, 14])
    d.kosong = asli
    d.p('Sumber interval: contoh dalam Panduan Pembelajaran dan Asesmen edisi revisi 2025. Sekolah boleh menetapkan interval lain.')
    d.h('Cara 4: persentase')
    d.p('Semester 1 memuat 6 tujuan pembelajaran dengan masing-masing 4 kriteria, jadi ada 24 kriteria. Murid yang mencapai 18 kriteria telah menguasai 18 : 24 x 100% = 75%.', 'Persentase = kriteria yang tercapai : seluruh kriteria x 100%')
    d.simpan('kriteria-ketercapaian-kktp')


def awal(k):
    d = Dok('ASESMEN AWAL DAN PEMETAAN KEBUTUHAN BELAJAR', k)
    d.identitas(ID + [('Materi berikutnya', 'Perubahan bentuk energi'), ('Waktu', '15 menit, sehari sebelum materi dimulai')])
    d.h('A. Pertanyaan awal')
    d.p('Bacakan pertanyaan bila ada murid yang belum lancar membaca. Hasilnya tidak masuk nilai rapor.')
    d.butir(['Sebutkan dua benda di rumah yang menghasilkan cahaya.', 'Apa yang kamu rasakan bila tangan didekatkan ke setrika yang baru dipakai?', 'Dari mana lampu di kelas mendapat energi?', 'Apa yang berubah ketika kipas angin dinyalakan?', 'Mengapa mainan tidak bergerak ketika baterainya habis?'],
            'Tulis 3 sampai 5 pertanyaan tentang pengetahuan yang dibutuhkan sebelum materi dimulai', n=5)
    d.h('B. Rekap kelas')
    s = ['11110', '11111', '11000', '11010', '11111', '10000', '11010', '11101']
    b = [(i + 1, MURID[i], *('Ya' if c == '1' else '-' for c in x), x.count('1')) for i, x in enumerate(s)]
    d.tabel(['No', 'Nama murid', 'P1', 'P2', 'P3', 'P4', 'P5', 'Jumlah'], b, [1, 6, 1.6, 1.6, 1.6, 1.6, 1.6, 2], n=12, tinggi=0.7)
    d.h('C. Pemetaan dan kegiatan')
    g = lambda a, z: ', '.join(MURID[i].split()[0] for i, x in enumerate(s) if a <= x.count('1') <= z)
    d.tabel(['Kebutuhan', 'Nama', 'Bahan', 'Cara belajar', 'Hasil yang dibuat'], [
        ('Perlu contoh nyata lebih banyak (0-2)', g(0, 2), 'Dua alat asli dan kartu bergambar', 'Mengamati bersama guru, satu alat setiap kali', 'Menempel kartu "energi awal, alat, energi akhir"'),
        ('Siap mengikuti kegiatan utama (3-4)', g(3, 4), 'Empat pos alat dan lembar pengamatan', 'Bekerja berpasangan, guru memeriksa di tengah kegiatan', 'Tabel pengamatan dan dua kalimat penjelasan'),
        ('Siap mendapat tantangan (5)', g(5, 5), 'Alat yang menghasilkan dua energi sekaligus', 'Menyelidiki sendiri, lalu menjelaskan kepada kelompok lain', 'Poster kecil atau penjelasan lisan')], [3.6, 3, 3.5, 3.6, 3.3], tinggi=2.2, n=3, ukuran=9)
    d.h('D. Pemeriksaan ulang')
    d.p('Pengelompokan berlaku untuk pertemuan 1 saja. Setelah tugas mandiri pada pertemuan 2, susun lagi sesuai hasil terbaru. Sebut kelompok dengan nama pos atau warna, bukan dengan tingkat kemampuan.', 'Tulis kapan kelompok ditinjau kembali')
    d.simpan('asesmen-awal-dan-pemetaan')


def observasi(k):
    d = Dok('LEMBAR OBSERVASI DAN CATATAN ANEKDOTAL', k, mendatar=True)
    d.identitas(ID + [('Kegiatan', 'Pengamatan empat pos alat'), ('Tanggal', 'Selasa, 4 Agustus 2026')])
    d.h('A. Ceklis observasi')
    d.p('Beri tanda "Ya" bila perilaku terlihat dan "-" bila belum terlihat. Amati satu atau dua kelompok setiap pertemuan bila kelasnya besar.', sambung=True)
    s = ['1110', '1111', '0101', '1101', '1111', '0100', '1111', '1110']
    amati = ['Menulis energi awal dan akhir dengan tepat', 'Mencatat tanda yang diamati', 'Bertanya atau menanggapi teman', 'Menyelesaikan tugas kelompok']
    d.tabel(['No', 'Nama murid', *([f'Perilaku {i}: ................' for i in range(1, 5)] if k else amati)],
            [(i + 1, MURID[i], *('Ya' if c == '1' else '-' for c in x)) for i, x in enumerate(s)], [1, 5, 5, 4.5, 5, 5], n=12, tinggi=0.7)
    d.h('B. Catatan anekdotal')
    d.p('Catat kejadian yang menonjol saja. Pisahkan apa yang terlihat dari tafsiran Anda.', sambung=True)
    d.tabel(['Waktu', 'Nama', 'Yang terlihat dan terdengar', 'Kemungkinan artinya', 'Tindak lanjut'], [
        ('08.05', 'Fajar', 'Menulis "energi awal: panas" untuk setrika. Saat ditanya, ia menunjuk kabel dan berkata, "Listriknya dari sini."', 'Fajar tahu sumbernya, tetapi menukar energi awal dan akhir.', 'Pakai kartu bergambar berurutan pada hari Kamis.'),
        ('08.20', 'Citra', 'Menunggu temannya selesai menulis, lalu menyalin jawabannya.', 'Belum yakin dengan jawabannya sendiri.', 'Minta Citra menjawab lisan dulu, baru menulis.'),
        ('08.40', 'Bella', 'Berkata, "Kipas juga ada bunyinya, jadi energinya dua."', 'Menemukan bahwa satu alat menghasilkan lebih dari satu energi.', 'Minta Bella menjelaskan temuannya di depan kelas.')], [2, 2.7, 8.5, 6.5, 6], n=4, tinggi=1.8)
    d.p('Hasil lembar ini dipakai untuk umpan balik dan perbaikan pembelajaran, bukan untuk nilai rapor.')
    d.simpan('lembar-observasi-dan-anekdotal')


def setahun(k):
    d = Dok('RENCANA KOKURIKULER SATU TAHUN', k, mendatar=True)
    d.identitas([('Sekolah', SEKOLAH), ('Kelas', 'IV'), ('Tahun ajaran', TAHUN), ('Alokasi setahun', '252 JP (kelas III, IV, dan V)')])
    d.h('A. Hasil analisis kebutuhan')
    d.p('Murid terbiasa bekerja sama, tetapi belum terbiasa memakai data sebagai alasan. Lampu dan kipas sering menyala tanpa dipakai. Karena itu sekolah mendahulukan penalaran kritis, kolaborasi, dan kemandirian.', 'Tulis kebutuhan murid, keadaan sekolah, dan dimensi yang didahulukan')
    d.h('B. Rencana kegiatan')
    b = [(1, 'Juli-Agustus', 'Penalaran Kritis, Kolaborasi', 'Gaya hidup hemat energi: "Detektif Hemat Energi"', 'Kolaboratif lintas disiplin ilmu', 'Mencatat pemakaian lampu, membuat ajakan, membandingkan data', 'IPAS, Matematika, Bahasa Indonesia, Seni dan Budaya', 42),
         (2, 'September-November', 'Kesehatan, Kemandirian', 'Tubuh bugar: "Jurnal Gerakku"', 'Gerakan 7 Kebiasaan Anak Indonesia Hebat', 'Senam, olahraga pilihan di rumah, dan jurnal mingguan', 'PJOK, IPAS', 84),
         (3, 'Januari-April', 'Kreativitas, Komunikasi', 'Kenali daerahku: "Peta Cerita Kampung"', 'Kolaboratif lintas disiplin ilmu', 'Wawancara warga, membuat peta besar, menceritakan tempat penting', 'IPAS, Bahasa Indonesia, Seni dan Budaya, Muatan Lokal', 84),
         (4, 'April-Juni', 'Kewargaan, Kolaborasi', 'Sekolahku bersih: "Hari Rawat Sekolah"', 'Cara lainnya (kegiatan khas sekolah)', 'Membagi area, merawat bersama orang tua, menilai hasilnya', 'Pendidikan Pancasila, IPAS', 42)]
    assert sum(x[-1] for x in b) == 252
    d.tabel(['No', 'Waktu', 'Dimensi profil lulusan', 'Tema dan nama kegiatan', 'Bentuk', 'Aktivitas utama', 'Mata pelajaran terkait', 'JP'], b, [0.9, 2.7, 3, 4.6, 4, 4.8, 4.4, 1.3], n=5, tinggi=1.5, ukuran=9)
    d.p('Jumlah: 252 JP, sama dengan alokasi setahun.', 'Jumlahkan JP. Kelas I dan II 216 JP; kelas III, IV, dan V 252 JP; kelas VI 224 JP')
    d.h('C. Pembagian peran')
    d.tabel(None, [('Kepala sekolah', 'Penanggung jawab; menyetujui rencana dan menunjuk koordinator.'), ('Koordinator', 'Mengatur jadwal, mengumpulkan rencana setiap kegiatan, dan memimpin refleksi guru.'), ('Guru kelas dan guru mata pelajaran', 'Menyusun rencana kegiatan, mendampingi murid, dan melakukan asesmen.'), ('Orang tua dan warga', 'Mendampingi kegiatan di rumah atau menjadi narasumber.')], [6, 19.7], tetap=1, tinggi=0.9)
    d.ttd(kanan='Koordinator Kokurikuler')
    d.simpan('rencana-kokurikuler-setahun')


def refleksi(k):
    d = Dok('JURNAL REFLEKSI DAN CATATAN PROSES KOKURIKULER', k)
    d.identitas([('Nama kegiatan', 'Detektif Hemat Energi'), ('Kelas', 'IV'), ('Dimensi yang dituju', 'Penalaran Kritis dan Kolaborasi')])
    d.h('A. Jurnal refleksi murid')
    d.p(f'Nama: {MURID[0]}        Minggu ke-: 3        Kelompok: 2', 'Nama, minggu, dan kelompok', sambung=True)
    d.tabel(None, [('Hari ini aku mengerjakan', 'Membuat diagram batang dari catatan lampu kelas.'), ('Yang baru aku tahu', 'Lampu paling sering menyala tanpa dipakai pada jam istirahat.'), ('Yang masih sulit', 'Menentukan angka di garis tegak supaya diagramnya cukup.'), ('Aku membantu kelompok dengan', 'Membacakan data, lalu Eka menggambar batangnya.'), ('Minggu depan aku ingin', 'Mengusulkan petugas lampu saat istirahat.')], [6, 11], tetap=1, tinggi=1.5)
    d.p('Murid yang belum lancar menulis boleh menjawab lisan atau menggambar. Guru menuliskan jawabannya.')
    d.h('B. Catatan proses guru')
    d.tabel(['Minggu', 'Nama murid', 'Kejadian yang terlihat', 'Dimensi', 'Tindak lanjut'], [
        (2, MURID[5], 'Lupa mencatat pada hari ketiga, lalu bertanya kepada penjaga sekolah untuk melengkapi data.', 'Penalaran Kritis', 'Beri pengingat harian di meja kelompok'),
        (3, MURID[0], 'Menunjuk batang tertinggi sebagai alasan memilih jam istirahat.', 'Penalaran Kritis', 'Minta Adit menanyakan pendapat teman sebelum memutuskan'),
        (4, MURID[1], 'Membagi tugas poster sesuai pilihan setiap anggota.', 'Kolaborasi', 'Minta Bella berbagi caranya dengan kelompok lain')], [1.6, 3.4, 5.6, 2.7, 3.7], n=4, tinggi=1.2, ukuran=9)
    d.h('C. Ringkasan untuk rapor')
    d.p(f'{MURID[0]}: sudah baik dalam penalaran kritis, dengan bukti memakai diagram untuk memberi alasan. Kolaborasinya berkembang; langkah berikutnya mendengarkan pendapat teman sebelum memutuskan.', 'Dimensi yang sudah baik, buktinya, dan langkah berikutnya')
    d.simpan('refleksi-dan-catatan-kokurikuler')


if __name__ == '__main__':
    for buat in (kisi, kktp, awal, observasi, setahun, refleksi):
        for kosong in (False, True):
            buat(kosong)
    print('selesai')
