"""Lampiran tahap 5: satu LKPD per mata pelajaran (lembar murid dan kunci guru). Jalankan: python scripts/lampiran/word_lkpd.py"""
from docx.shared import Cm, Pt

from data import KELUARAN
from word import Dok


def buat(slug, mapel, kelas, judul, tujuan, isi, catatan, alat=None):
    for guru in (False, True):
        d = Dok(f'{"KUNCI " if guru else ""}LKPD {mapel.upper()}', not guru)
        d.d.sections[0].top_margin = d.d.sections[0].bottom_margin = Cm(1.4)
        d.d.sections[0].footer.paragraphs[0].runs[0].text = ('Kunci dan panduan guru' if guru else 'Lembar kerja murid') + ' | guru.permadi.dev'
        p = d.d.add_paragraph()
        r = p.add_run(judul)
        r.bold, r.font.size = True, Pt(13)
        d.d.add_paragraph(f'Kelas {kelas}' if guru else f'Nama: ..................................        Kelas: {kelas}        Tanggal: ....................')
        d.h('Tujuan')
        d.d.add_paragraph(tujuan)
        if alat:
            d.h('Alat dan bahan')
            d.d.add_paragraph(alat)
        for jenis, *a in isi:
            if jenis == 'h':
                d.h(a[0])
            elif jenis == 'p':
                d.d.add_paragraph(a[0])
            elif jenis == 'langkah':
                asli, d.kosong = d.kosong, False
                d.butir(a[0], '')
                d.kosong = asli
            elif jenis == 'tabel':
                kepala, baris, lebar, tetap, tinggi = a
                d.tabel(kepala, baris, lebar, tetap=tetap, tinggi=tinggi)
            elif jenis == 'soal':
                for i, (q, j, n) in enumerate(a[0], 1):
                    f = d.d.add_paragraph(f'{i}. {q}').paragraph_format
                    f.keep_with_next = True
                    if guru:
                        d.d.add_paragraph().add_run('Jawaban: ' + j).italic = True
                    else:
                        for x in range(n):
                            d.d.add_paragraph('.' * 118).paragraph_format.keep_with_next = x < n - 1
        d.h('Yang aku pelajari')
        if guru:
            d.d.add_paragraph('Jawaban murid beragam. Terima selama sesuai dengan kegiatannya.')
            d.h('Catatan untuk guru')
            d.butir(catatan, '')
        else:
            d.d.add_paragraph('Aku sudah bisa ' + '.' * 95)
            d.d.add_paragraph('Aku masih bingung ' + '.' * 89)
        d.d.save(KELUARAN / f'{"kunci-lkpd" if guru else "lkpd"}-{slug}.docx')


buat('bahasa-indonesia', 'Bahasa Indonesia', 'IV', 'Mencari Ide Pokok dan Ide Pendukung', 'Aku dapat menemukan ide pokok dan ide pendukung, lalu menulis satu paragraf.', [
    ('h', 'Baca teks ini'), ('p', 'Kebun Sekolah Kami'),
    ('p', 'Kebun sekolah kami dirawat bergiliran oleh beberapa kelas. Kelas IV menyiram tanaman setiap pagi. Kelas V mencabut rumput pada hari Rabu. Kelas VI membuat pupuk dari daun kering.'),
    ('p', 'Hasil kebun dimanfaatkan dengan baik. Kangkung dimasak bersama. Cabai dibagikan kepada warga sekolah. Sebagian bijinya disimpan untuk ditanam lagi.'),
    ('h', 'Lengkapi tabel'), ('tabel', ['Paragraf', 'Ide pokok', 'Dua ide pendukung'], [(1, 'Kebun sekolah dirawat bergiliran oleh beberapa kelas.', 'Kelas IV menyiram tanaman. Kelas V mencabut rumput. (Boleh juga: kelas VI membuat pupuk.)'), (2, 'Hasil kebun dimanfaatkan dengan baik.', 'Kangkung dimasak bersama. Cabai dibagikan. (Boleh juga: biji disimpan.)')], [2, 6.5, 8.5], 1, 2.2),
    ('h', 'Jawab pertanyaan'), ('soal', [('Kapan kelas V mencabut rumput?', 'Pada hari Rabu.', 1), ('Apa arti kata "bergiliran"?', 'Berganti-ganti menurut urutan.', 1),
        ('Tulis satu paragraf berisi 4 kalimat dengan ide pokok: "Kelas kami selalu bersih."', 'Contoh: Kelas kami selalu bersih. Setiap pagi, dua murid menyapu lantai. Sampah dipilah sebelum dibuang. Setelah belajar, kami merapikan meja bersama.', 5)])],
    ['Ide pokok di kedua paragraf berada pada kalimat pertama. Pada latihan berikutnya, pakai teks yang ide pokoknya di akhir.', 'Murid yang kesulitan boleh mendengar teks dibacakan, lalu menandai kalimat yang menjelaskan isi seluruh paragraf.', 'Nilai paragraf dari hubungan antarkalimat lebih dulu, baru ejaan.'])

buat('matematika', 'Matematika', 'IV', 'Menemukan Pecahan Senilai dengan Lipatan Kertas', 'Aku dapat menemukan pecahan senilai dan menjelaskan alasannya.', [
    ('h', 'Lakukan'), ('langkah', ['Lipat kertas menjadi 2 bagian sama besar. Warnai 1 bagian.', 'Lipat lagi sehingga menjadi 4 bagian sama besar. Buka dan hitung bagian yang berwarna.', 'Lipat sekali lagi sehingga menjadi 8 bagian sama besar. Buka dan hitung lagi.']),
    ('tabel', ['Banyak bagian seluruhnya', 'Bagian yang berwarna', 'Pecahan'], [(2, 1, '1/2'), (4, 2, '2/4'), (8, 4, '4/8')], [6, 6, 5], 1, 1),
    ('h', 'Jawab pertanyaan'), ('soal', [('Apakah luas bagian yang berwarna berubah? Apa artinya bagi ketiga pecahan itu?', 'Tidak berubah. Jadi, 1/2, 2/4, dan 4/8 senilai.', 2),
        ('Lengkapi: 1/3 = .../6 dan 3/4 = .../8', '1/3 = 2/6 dan 3/4 = 6/8.', 1), ('Bella makan 2/4 roti. Dimas makan 1/2 roti yang ukurannya sama. Siapa yang makan lebih banyak? Jelaskan.', 'Sama banyak, karena 2/4 senilai dengan 1/2.', 2),
        ('Mana yang lebih besar, 1/3 atau 1/4? Gambarlah untuk membuktikannya.', '1/3 lebih besar. Benda utuh yang dibagi menjadi 3 menghasilkan bagian yang lebih besar daripada dibagi menjadi 4.', 3)])],
    ['Pastikan bagian lipatan sama besar. Kertas lipat persegi paling mudah dipakai.', 'Sebagian murid mengira 1/4 lebih besar karena 4 lebih besar daripada 3. Bandingkan dua kertas yang ukuran utuhnya sama.', 'Setelah murid paham dari lipatan, tunjukkan bahwa pembilang dan penyebut dikalikan bilangan yang sama.'], 'Satu lembar kertas dan pensil warna')

buat('ipas', 'IPAS', 'V', 'Bagaimana Cahaya Merambat?', 'Aku dapat menyelidiki arah rambat cahaya dan menulis kesimpulan dari hasil pengamatan.', [
    ('p', 'Hati-hati: jangan menyorotkan cahaya ke mata.'), ('h', 'Dugaanku'), ('soal', [('Apa yang terjadi pada cahaya senter bila salah satu lubang karton digeser?', 'Dugaan murid beragam. Jangan disalahkan sebelum percobaan.', 2)]),
    ('h', 'Lakukan'), ('langkah', ['Buat lubang pada tiga karton dengan tinggi yang sama.', 'Dirikan karton berbaris dengan jarak kira-kira 10 cm. Letakkan kertas putih di belakang karton terakhir.', 'Nyalakan senter di depan karton pertama. Atur sampai titik cahaya terlihat pada kertas.', 'Geser karton kedua ke samping sejauh 3 cm. Amati lagi.', 'Kembalikan karton kedua, lalu amati sekali lagi.']),
    ('tabel', ['Susunan lubang', 'Titik cahaya pada kertas'], [('Ketiganya sejajar', 'Terlihat'), ('Karton kedua digeser', 'Tidak terlihat'), ('Disejajarkan kembali', 'Terlihat')], [8, 9], 1, 0.9),
    ('h', 'Simpulkan'), ('soal', [('Mengapa titik cahaya hilang saat karton digeser?', 'Cahaya terhalang karton karena lubangnya tidak lagi segaris.', 2), ('Apa kesimpulanmu tentang arah rambat cahaya?', 'Cahaya merambat lurus.', 1), ('Sebutkan satu bukti lain di sekitarmu.', 'Contoh: berkas cahaya matahari yang masuk lewat celah tampak lurus.', 1)])],
    ['Coba alatnya sebelum pelajaran. Ruang yang agak gelap memudahkan pengamatan.', 'Pakai penggaris untuk menyamakan tinggi lubang. Guru yang melubangi karton tebal.', 'Bila titik cahaya tetap terlihat setelah digeser, lubangnya terlalu besar atau pergeserannya kurang jauh.'], 'Senter, tiga karton tebal, penjepit atau tanah liat untuk menegakkan karton, kertas putih, dan penggaris')

buat('pendidikan-pancasila', 'Pendidikan Pancasila', 'IV', 'Hak dan Kewajibanku di Sekolah', 'Aku dapat membedakan hak dan kewajiban serta menerapkannya di sekolah.', [
    ('h', 'Pasangkan hak dengan kewajiban'), ('p', 'Hak adalah hal yang seharusnya kita terima. Kewajiban adalah hal yang harus kita lakukan.'),
    ('tabel', ['Hakku', 'Kewajiban yang menyertainya'], [('Belajar dengan tenang', 'Tidak mengganggu teman yang sedang belajar'), ('Memakai buku perpustakaan', 'Merawat dan mengembalikan buku tepat waktu'), ('Menyampaikan pendapat', 'Mendengarkan pendapat orang lain'), ('Belajar di kelas yang bersih', 'Membuang sampah pada tempatnya dan melaksanakan piket')], [7, 10], 1, 1.3),
    ('h', 'Baca cerita, lalu jawab'), ('p', 'Hari ini kelompok Citra bertugas piket. Dua temannya langsung bermain. Citra menyapu sendiri, padahal ia juga ingin beristirahat.'),
    ('soal', [('Kewajiban apa yang belum dilakukan kedua teman Citra?', 'Melaksanakan piket bersama kelompoknya.', 1), ('Hak siapa yang terganggu? Jelaskan.', 'Hak Citra untuk beristirahat, karena ia mengerjakan tugas teman-temannya.', 2), ('Apa yang dapat dikatakan Citra dengan santun?', 'Contoh: "Ayo kita selesaikan piket bersama, supaya kita semua bisa istirahat."', 2)]),
    ('h', 'Janjiku minggu ini'), ('soal', [('Tulis satu kewajiban yang akan kamu lakukan dan kapan melakukannya.', 'Jawaban beragam, tetapi harus dapat dilakukan dan diperiksa.', 2)])],
    ['Terima pasangan kewajiban lain selama alasannya masuk akal.', 'Hindari memakai kejadian nyata murid di kelas agar tidak ada yang dipermalukan.', 'Tanyakan kembali janji murid pada akhir minggu tanpa memberi nilai angka.'])

buat('agama-dan-budi-pekerti', 'Pendidikan Agama dan Budi Pekerti', 'IV', 'Berbuat Baik kepada Orang Tua, Keluarga, dan Guru', 'Aku dapat memberi contoh perbuatan baik menurut ajaran agamaku dan melakukannya.', [
    ('h', 'Tulis perbuatan baik'), ('tabel', ['Kepada', 'Perkataan yang baik', 'Perbuatan yang baik'], [('Orang tua', 'Berpamitan dan meminta izin dengan santun', 'Membantu pekerjaan rumah'), ('Saudara', 'Mengucapkan terima kasih', 'Berbagi dan meminjamkan barang'), ('Guru', 'Memberi salam dan bertanya dengan santun', 'Mendengarkan saat guru menjelaskan')], [3, 7, 7], 1, 1.6),
    ('h', 'Hubungkan dengan ajaran agamaku'), ('soal', [('Tulis satu ajaran atau kisah dalam agamamu tentang menghormati orang tua atau guru.', 'Diisi sesuai agama murid. Guru agama memeriksa ketepatan ajaran dan sumbernya.', 3)]),
    ('h', 'Catatan kebaikanku'), ('p', 'Lakukan satu perbuatan baik setiap hari. Tulis perasaanmu, bukan untuk dipamerkan.'),
    ('tabel', ['Hari', 'Yang kulakukan', 'Perasaanku'], [('Senin', 'Mencuci piring setelah makan', 'Senang karena Ibu dapat beristirahat'), ('Selasa', 'Membantu adik belajar', 'Sabar, walaupun agak lelah'), ('Rabu', 'Menyapa guru lebih dulu', 'Lebih berani')], [2.5, 8, 6.5], 1, 1.2)],
    ['Lembar ini dapat dipakai untuk semua agama. Guru agama menambahkan dalil atau kutipan kitab suci dari buku teks resmi.', 'Bagi murid yang tidak tinggal dengan orang tua, ganti dengan wali atau orang yang merawatnya.', 'Catatan kebaikan bukan bahan perlombaan dan tidak perlu dibacakan tanpa persetujuan murid.'])

buat('seni-rupa', 'Seni Rupa', 'IV', 'Berburu Unsur Rupa di Sekitarku', 'Aku dapat mengenali unsur rupa pada benda dan memakainya dalam karya.', [
    ('h', 'Amati tiga benda'), ('tabel', ['Benda', 'Garis', 'Bentuk', 'Warna', 'Tekstur'], [('Daun', 'Melengkung', 'Lonjong', 'Hijau', 'Agak kasar'), ('Batu bata', 'Lurus', 'Balok', 'Merah bata', 'Kasar'), ('Botol minum', 'Lurus dan melengkung', 'Tabung', 'Biru', 'Licin')], [3.5, 3.5, 3.3, 3.2, 3.5], 0, 1.1),
    ('h', 'Buat karyamu'), ('langkah', ['Letakkan benda bertekstur di bawah kertas, lalu gosok dengan krayon.', 'Ulangi dengan dua benda lain.', 'Tambahkan garis dan warna sehingga menjadi gambar suasana di sekitarmu.']),
    ('h', 'Ceritakan karyamu'), ('soal', [('Tekstur benda apa saja yang kamu pakai?', 'Sesuai karya murid, misalnya daun, anyaman, dan kulit kayu.', 1), ('Perasaan atau harapan apa yang ingin kamu tunjukkan?', 'Jawaban beragam dan dihubungkan dengan warna atau garis yang dipilih.', 2), ('Tulis satu hal yang kamu sukai dari karya teman. Pakai kata garis, bentuk, warna, atau tekstur.', 'Contoh: "Aku suka tekstur daun di karyamu karena pohonnya tampak nyata."', 2)])],
    ['Isi tabel di kunci ini hanya contoh. Warna dan tekstur bergantung pada benda yang dipilih murid.', 'Nilai pemakaian unsur rupa dan penjelasannya, bukan kemiripan gambar.', 'Siapkan benda berpermukaan jelas untuk murid yang sulit melihat.'], 'Kertas gambar tipis, krayon, dan benda bertekstur seperti daun, koin, atau anyaman')

buat('pjok', 'PJOK', 'IV', 'Lempar Tangkap: Cara Mana yang Paling Berhasil?', 'Aku dapat menyesuaikan gerak melempar dan menangkap dengan jarak.', [
    ('p', 'Lakukan pemanasan lebih dulu. Lempar setinggi dada teman dan pastikan teman sudah siap.'),
    ('h', 'Lakukan berpasangan'), ('langkah', ['Berdiri berhadapan dengan jarak 2 meter. Lempar dan tangkap 10 kali. Hitung tangkapan yang berhasil.', 'Ulangi pada jarak 3 meter dan 4 meter.', 'Pilih jarak yang paling sulit. Ubah caramu, lalu coba 10 kali lagi.']),
    ('tabel', ['Jarak', 'Berhasil dari 10', 'Gerak yang membantu'], [('2 meter', 9, 'Mata melihat bola'), ('3 meter', 7, 'Satu kaki melangkah ke depan'), ('4 meter', 5, 'Tangan mengikuti arah lemparan'), ('Percobaan ulang', 7, 'Lutut ditekuk saat menangkap')], [4, 4, 9], 1, 1),
    ('h', 'Jawab pertanyaan'), ('soal', [('Pada jarak berapa hasilmu paling banyak?', 'Sesuai data murid. Pada contoh ini, 2 meter.', 1), ('Gerak apa yang kamu ubah pada percobaan ulang? Apa akibatnya?', 'Sesuai data murid. Contoh: menekuk lutut membuat tangkapan bertambah dari 5 menjadi 7.', 2), ('Bagaimana kamu dan temanmu bermain dengan adil?', 'Contoh: menghitung dengan jujur dan menunggu teman siap.', 1)])],
    ['Angka pada tabel adalah contoh.', 'Pakai bola ringan. Beri jarak antarpasangan agar bola tidak mengenai kelompok lain.', 'Sediakan pilihan jarak lebih dekat, bola lebih besar, atau posisi duduk bagi murid yang memerlukan.', 'Bandingkan hasil murid dengan percobaannya sendiri, bukan dengan teman.'], 'Bola ringan, pita atau kapur penanda jarak, dan alat tulis')

buat('bahasa-inggris', 'Bahasa Inggris', 'IV', 'Things in My Classroom', 'Aku dapat menyebut dan menulis benda di kelas dalam bahasa Inggris.', [
    ('h', 'Look and count'), ('p', 'Lihat sekeliling kelas. Hitung bendanya, lalu lengkapi kalimatnya. Pakai "There is" untuk satu benda dan "There are" untuk lebih dari satu.'),
    ('tabel', ['Benda', 'Bahasa Inggris', 'Jumlah', 'Kalimat'], [('papan tulis', 'whiteboard', 1, 'There is one whiteboard.'), ('jendela', 'window', 4, 'There are four windows.'), ('kursi', 'chair', 9, 'There are nine chairs.'), ('jam dinding', 'clock', 1, 'There is one clock.')], [3.3, 3.7, 2.2, 7.8], 1, 1),
    ('h', 'Ask your friend'), ('p', 'Tanyakan kepada dua teman: "What is in your bag?" Tulis jawabannya.'),
    ('tabel', ["Friend's name", 'Answer'], [('Gita', 'There is a book. There are two pencils.'), ('Hadi', 'There is a bottle.')], [5, 12], 0, 1.2),
    ('h', 'Write'), ('soal', [('Tulis dua kalimat tentang kelasmu.', 'Contoh: There is one door. There are two fans.', 2)])],
    ['Jumlah benda mengikuti keadaan kelas Anda.', 'Ucapkan katanya bersama sebelum murid menulis. Tambahkan gambar bila murid belum mengenal kata tersebut.', 'Akhiran -s sering tertinggal. Beri contoh ulang dengan suara jelas, tidak perlu menghentikan murid di tengah kalimat.'])

buat('muatan-lokal', 'Muatan Lokal', 'IV', 'Kata Sapaan Keluarga di Daerahku', 'Aku dapat menanyakan, mencatat, dan memakai kata sapaan bahasa daerah dengan santun.', [
    ('h', 'Wawancarai anggota keluarga'), ('p', 'Tanyakan: "Apa sapaan ini dalam bahasa daerah kita? Kapan dipakai?"'),
    ('tabel', ['Bahasa Indonesia', 'Bahasa daerahku', 'Dipakai kepada siapa'], [('Ayah', 'Bapa', 'Ayah sendiri'), ('Kakak laki-laki', 'Aa atau Akang', 'Kakak atau laki-laki yang sedikit lebih tua'), ('Kakak perempuan', 'Teteh', 'Kakak atau perempuan yang sedikit lebih tua'), ('Kakek', 'Aki', 'Kakek atau laki-laki lanjut usia'), ('Nenek', 'Nini', 'Nenek atau perempuan lanjut usia')], [4.5, 5, 7.5], 1, 1),
    ('h', 'Pakai dalam percakapan'), ('soal', [('Nama bahasa daerahku:', 'Pada contoh ini, bahasa Sunda.', 1), ('Siapa yang kamu wawancarai?', 'Sesuai kegiatan murid.', 1), ('Tulis percakapan pendek saat meminta izin kepada orang yang lebih tua.', 'Dalam bahasa daerah masing-masing. Periksa pilihan kata santunnya bersama penutur setempat.', 4), ('Mengapa sapaan santun perlu dijaga?', 'Contoh: untuk menghormati orang lain dan melestarikan bahasa daerah.', 2)])],
    ['Contoh kunci memakai bahasa Sunda. Sapaan dapat berbeda antarkeluarga dan antarwilayah, jadi jangan langsung menyalahkan jawaban murid.', 'Murid dari daerah lain boleh memakai bahasa keluarganya. Bandingkan kesamaannya di kelas.', 'Sesuaikan dengan muatan lokal yang ditetapkan pemerintah daerah Anda.'])
print('selesai')
