# Laporan Analisis Konten terhadap Sumber Resmi

- **Tanggal analisis:** 11 Oktober 2026
- **Yang diperiksa:** 68 file Markdown di `content/` (±143 KB)
- **Pembanding:** dokumen di `ceklisguru/sumber/md/` (hasil konversi PDF resmi)
- **Status:** temuan A1–A11 dan B1–B3 sudah diperbaiki pada 11 Oktober 2026; butir di "Batas pemeriksaan" masih terbuka

## Ringkasan

Konten masih ditulis dengan kerangka lama (Kurikulum Merdeka + P5 + Profil Pelajar Pancasila). Dokumen sumber sudah memakai kerangka baru: pembelajaran mendalam, kokurikuler, dan delapan dimensi profil lulusan. Ada 11 temuan yang bertentangan dengan sumber, 3 topik yang belum ada, dan 1 keputusan penamaan yang masih terbuka.

## Sumber yang dipakai

| Kode | Dokumen | Nomor |
|---|---|---|
| S1 | Peraturan tentang Kurikulum (perubahan atas Permendikbudristek 12/2024) | Permendikdasmen 13 Tahun 2025 |
| S2 | Standar Kompetensi Lulusan | Permendikdasmen 10 Tahun 2025 |
| S3 | Standar Isi | Permendikdasmen 12 Tahun 2025 |
| S4 | Standar Proses | Permendikdasmen 1 Tahun 2026 |
| S5 | Capaian Pembelajaran | Kepka BSKAP 046/H/KR/2025 |
| S6 | Perubahan atas Capaian Pembelajaran | Kepka BKPDM 020 Tahun 2026 |
| S7 | Alur Perkembangan Kompetensi | Kepka BSKAP 058/H/KR/2025 |
| S8 | Pedoman Implementasi Pembelajaran Mendalam | Kepmendikdasmen 126/P/2025 |
| S9 | Pedoman Implementasi Koding dan Kecerdasan Artifisial | Kepmendikdasmen 127/P/2025 |
| S10 | Panduan Pembelajaran dan Asesmen | edisi revisi 2025 |
| S11 | Panduan Kokurikuler | BSKAP, 2025 |
| S12 | Panduan Kurikulum Satuan Pendidikan | 2025 |
| S13 | Panduan Mata Pelajaran (B. Indonesia, Matematika, IPAS, Pend. Pancasila, B. Inggris, PJOK, Seni Rupa, Seni Musik) | revisi 2025 |
| S14 | Panduan Pemanfaatan Kecerdasan Artifisial untuk Guru | 2025 |
| S15 | Naskah Akademik Pembelajaran Mendalam | 2025 |

Standar Sarana dan Prasarana (Permendikbudristek 22/2023) dan Standar Tenaga Kependidikan (Permendikdasmen 21/2025) tersedia, tetapi tidak ada klaim konten yang perlu dicocokkan dengannya.

## Cara pemeriksaan

1. Semua file di `content/3.administrasi` dan `content/4.kurikulum-merdeka` dibaca utuh, ditambah sembilan halaman lain yang padat klaim (pembelajaran mendalam, regulasi, FAQ, alat AI, platform resmi, IPAS, Bahasa Inggris, Seni, Muatan Lokal).
2. Seluruh 68 file dipindai dengan kata kunci (nama kurikulum, P5, nomor regulasi, nama platform, istilah asesmen).
3. Setiap klaim dicocokkan dengan teks sumber; rujukan pasal atau bagian dicatat di kolom "Bukti".

## Temuan A — Bertentangan dengan sumber

Status: `[ ]` belum diperbaiki, `[x]` sudah.

| # | Status | Di konten sekarang | Menurut sumber | Bukti | File terdampak |
|---|---|---|---|---|---|
| A1 | [x] | P5 dengan 6 dimensi Profil Pelajar Pancasila | Kokurikuler dengan 8 dimensi profil lulusan: keimanan dan ketakwaan terhadap Tuhan YME, kewargaan, penalaran kritis, kreativitas, kolaborasi, kemandirian, kesehatan, komunikasi. Istilah "P5" tidak muncul di S1 maupun S11 | S1 Pasal 16–17; S2 | `4.kurikulum-merdeka/6.projek-p5/*` (3 file), `3.administrasi/12.administrasi-projek-p5.md`, serta sebutan di `3.administrasi/1`, `3`, `7`, `14`; `4.kurikulum-merdeka/1`, `2`; `7.teknologi-digital/1`; `91.sumber-daya-referensi/4` |
| A2 | [x] | Wajib minimal 2 tema P5 per tahun, dipilih dari tema nasional (Kearifan Lokal, Kewirausahaan, Bhinneka Tunggal Ika, dst.) | Tema dikembangkan satuan pendidikan. Panduan hanya memberi tema inspirasi: Generasi sehat dan bugar; Peduli dan berbagi; Aku cinta Indonesia; Hidup hemat dan produktif; Berkarya untuk sesama dan bangsa; Gaya hidup berkelanjutan. Bentuk kegiatan: pembelajaran kolaboratif lintas disiplin ilmu, Gerakan 7 Kebiasaan Anak Indonesia Hebat, dan/atau cara lainnya | S1 Pasal 16, 18; S11 bagian perencanaan | sama dengan A1, plus `91.sumber-daya-referensi/4.faq.md` |
| A3 | [x] | Rapor P5 dicetak terpisah, dibagikan sekali di akhir tahun; skala Mulai Berkembang s.d. Sangat Berkembang | Asesmen kokurikuler dilaporkan dalam kolom tersendiri pada rapor hasil belajar; deskripsi didasarkan pada asesmen formatif dan sumatif | S11 bagian asesmen | `3.administrasi/12.administrasi-projek-p5.md`, `4.kurikulum-merdeka/6.projek-p5/3.dokumentasi-pelaporan.md` |
| A4 | [x] | Kokurikuler 20–30% dari total JP, intrakurikuler 70–80% | Alokasi tetap per kelas: 216 JP (kelas I dan II), 252 JP (kelas III–V), 224 JP (kelas VI) per tahun | S1 Lampiran II Tabel 1–5 | `4.kurikulum-merdeka/2.struktur-kurikulum-sd.md` |
| A5 | [x] | Bahasa Inggris mapel pilihan; ada ringkasan CP Fase A | Mapel wajib kelas III–VI (72 JP/tahun; 64 JP di kelas VI). CP menyatakan "diwajibkan mulai dari Fase B"; tidak ada CP Fase A | S1 Lampiran II Tabel 3–5; S5 bagian V.1 | `4.kurikulum-merdeka/2.struktur-kurikulum-sd.md`, `5.materi-bahan-ajar/8.bahasa-inggris.md` |
| A6 | [x] | Pembelajaran mendalam dijelaskan dengan 3 pilar: koneksi konseptual, aplikasi autentik, metakognisi; disebut "selaras dengan Kurikulum Merdeka" | Prinsip: berkesadaran, bermakna, menggembirakan. Pengalaman belajar: memahami, mengaplikasi, merefleksi. Didukung praktik pedagogis, lingkungan belajar, pemanfaatan digital, dan kemitraan pembelajaran. Pembelajaran mendalam masuk kerangka dasar kurikulum, bukan sekadar salah satu strategi | S1 Pasal 3 dan Lampiran I; S4 Pasal 3; S8 | `6.strategi-metode/6.deep-learning.md` |
| A7 | [x] | Tiga jenis asesmen: diagnostik, formatif, sumatif | Dua jenis: formatif dan sumatif. Asesmen di awal pembelajaran termasuk formatif. Istilah "asesmen diagnostik" dipakai untuk pendidikan khusus. Asesmen di awal tahun bersifat opsional | S10 bagian Perencanaan Asesmen | `4.kurikulum-merdeka/5.asesmen.md`, `4.kurikulum-merdeka/4.pembelajaran-berdiferensiasi.md`, `3.administrasi/7.modul-ajar.md` |
| A8 | [x] | Modul Ajar menggantikan RPP; komponen "profil pelajar pancasila" | Perencanaan pembelajaran dapat berupa RPP atau modul ajar. Dokumen paling sedikit memuat tujuan pembelajaran, langkah pembelajaran, dan penilaian/asesmen. Yang dirujuk adalah dimensi profil lulusan | S4 Pasal 4–5; S10 bagian Perencanaan Pembelajaran | `3.administrasi/7.modul-ajar.md`, `3.administrasi/1.daftar-lengkap.md` |
| A9 | [x] | Kutipan CP B. Indonesia Fase A: "…membaca kata-kata dengan pola kombinasi vokal dan konsonan yang telah dikenalinya dengan fasih"; elemen "Membaca" | Kalimat itu tidak ada di S5. Fase A, elemen "Membaca dan Memirsa": "Membaca kata-kata sederhana dengan fasih dari bacaan dan/atau tayangan yang dipirsa tentang diri, keluarga, kesehatan, dan/atau lingkungan sekitar; dan memahami isi bacaan dan/atau tayangan yang dipirsa…" | S5 bagian Bahasa Indonesia, Fase A butir 1.2 | `4.kurikulum-merdeka/3.capaian-pembelajaran-cp.md` |
| A10 | [x] | Regulasi disebut tanpa nomor; memakai "Permendikbudristek" dan "Kemendikbudristek" | Lihat tabel sumber S1–S9 di atas; kementeriannya Kemendikdasmen | S1–S9 | `91.sumber-daya-referensi/2.peraturan-juknis.md`, `91.sumber-daya-referensi/1.link-resmi.md`, `4.kurikulum-merdeka/3.capaian-pembelajaran-cp.md`, `7.teknologi-digital/1.platform-resmi.md` |
| A11 | [x] | Platform Merdeka Mengajar (PMM) sebagai pusat pelatihan, perangkat ajar, dan pengelolaan kinerja | PMM tidak disebut di sumber mana pun. Yang dirujuk: Rumah Pendidikan (24 kali), Sistem Informasi Kurikulum Nasional/SIKN (17 kali), Ruang GTK (7 kali) | S8, S9, S10, S12, S14 | `7.teknologi-digital/1.platform-resmi.md`, `91.sumber-daya-referensi/1.link-resmi.md`, `8.pengembangan-profesional/1`, `3`, `5` |

## Temuan B — Belum ada di konten

| # | Status | Topik | Isi menurut sumber | Bukti |
|---|---|---|---|---|
| B1 | [x] | Koding dan Kecerdasan Artifisial | Mapel pilihan kelas V–VI, 2 JP/minggu (72 JP/tahun; 64 JP di kelas VI), diselenggarakan bertahap mulai tahun ajaran 2025–2026, disediakan sesuai sumber daya sekolah | S1 Pasal 32A dan Lampiran II Tabel 4–5; S9 |
| B2 | [x] | Gerakan 7 Kebiasaan Anak Indonesia Hebat dan alur perkembangan kompetensi | Salah satu bentuk kokurikuler; alur perkembangan kompetensi ditetapkan tersendiri | S1 Pasal 16–17; S7; S11 |
| B3 | [x] | Alokasi JP per mapel per kelas | Tabel lengkap kelas I–VI; 1 JP = 35 menit; Muatan Lokal paling banyak 2 JP/minggu; Seni dan Budaya: sekolah menyediakan minimal 1 jenis seni, murid memilih 1 | S1 Lampiran II |

Halaman `7.teknologi-digital/4.ai-tools.md` membahas alat AI, tetapi belum merujuk S14.

## Temuan C — Sudah sesuai

- Pembagian Fase A (kelas I–II), B (III–IV), C (V–VI).
- IPAS mulai kelas III.
- Matematika dan IPAS 5 JP/minggu, berlaku untuk kelas III–V (kelas I Matematika 4 JP/minggu).
- Nilai formatif tidak dipakai untuk rapor; nilai rapor diolah dari sumatif.
- Guru tidak wajib menyusun modul ajar yang tebal (jawaban di FAQ sejalan dengan S4 dan S10).

## Temuan D — Istilah

- Sumber memakai kata "murid" (didefinisikan di S4 Pasal 1); konten memakai "siswa" dan "peserta didik" bergantian.
- Sumber memakai nama mapel "Seni dan Budaya"; konten memakai "Seni Rupa, Musik, Tari & Teater".
- Rubrik contoh di S10 memakai empat tahap: baru berkembang, layak, cakap, mahir.

## Keputusan penamaan

**Nama "Kurikulum Merdeka".** Dipakai di sekitar 30 file, nama folder `4.kurikulum-merdeka`, dan file `11.rapor-kurikulum-merdeka.md`. Nama ini tidak muncul di S1 dan hanya 14 kali di seluruh sumber (sebagian besar di S15). Sumber tidak menyatakan nama itu dicabut. Mengganti nama folder berarti URL halaman ikut berubah.

**Keputusan (11 Oktober 2026):** ganti semua, termasuk URL. URL lama dialihkan ke URL baru lewat `routeRules` di `nuxt.config.ts`.

## Batas pemeriksaan

- Ringkasan CP per mapel di `5.materi-bahan-ajar` baru dicocokkan untuk Bahasa Inggris dan IPAS; tujuh mapel lain belum diperiksa kalimat per kalimat.
- Bagian `1.pendahuluan`, `2.mulai-di-sini`, `8.pengembangan-profesional`, dan `9.kesejahteraan-soft-skills` hanya dipindai dengan kata kunci.
- S6 hasil konversinya berantakan; tampaknya mengubah CP mapel Pendidikan Agama dan Budi Pekerti, tetapi isinya belum dapat dipastikan.
- Beberapa halaman sumber berkeyakinan OCR rendah (tercatat di `ceklisguru/sumber/md-konversi.log`).
- URL platform baru tidak dapat diverifikasi dari sumber.
- Klaim "pemerintah meniadakan ranking di rapor" tidak ditemukan di S10.
- Klaim soal PPG, sertifikasi, BOS, dan TPG tidak punya dokumen pembanding di folder sumber.

## Urutan perbaikan yang disarankan

1. `4.kurikulum-merdeka/` — struktur, CP, asesmen, dan halaman P5 menjadi kokurikuler (A1–A5, A7, A9, B1–B3).
2. `3.administrasi/` — modul ajar, daftar administrasi, rapor, administrasi kokurikuler, kalender (A1, A3, A8).
3. `6.strategi-metode/6.deep-learning.md` (A6).
4. `91.sumber-daya-referensi/` dan `7.teknologi-digital/1.platform-resmi.md` — regulasi, tautan, platform (A10, A11).
5. `5.materi-bahan-ajar/` — Bahasa Inggris dulu, lalu pemeriksaan CP per mapel terhadap S13.
6. Penyeragaman istilah di seluruh konten (D), setelah keputusan penamaan diambil.

## Catatan perbaikan (11 Oktober 2026)

Kolom "File terdampak" pada tabel temuan masih memakai nama file lama. Padanannya:

| Lama | Baru |
|---|---|
| `content/4.kurikulum-merdeka/` | `content/4.kurikulum/` |
| `4.kurikulum-merdeka/6.projek-p5/1.panduan-umum.md` | `4.kurikulum/6.kokurikuler/1.panduan-umum.md` |
| `4.kurikulum-merdeka/6.projek-p5/2.contoh-tema-projek.md` | `4.kurikulum/6.kokurikuler/2.contoh-tema-kegiatan.md` |
| `4.kurikulum-merdeka/6.projek-p5/3.dokumentasi-pelaporan.md` | `4.kurikulum/6.kokurikuler/3.asesmen-pelaporan.md` |
| `3.administrasi/11.rapor-kurikulum-merdeka.md` | `3.administrasi/11.rapor.md` |
| `3.administrasi/12.administrasi-projek-p5.md` | `3.administrasi/12.administrasi-kokurikuler.md` |
| `server/mcp/prompts/perencanaan-p5.ts` | `server/mcp/prompts/perencanaan-kokurikuler.ts` |

Yang dikerjakan:

- Halaman kurikulum, struktur (dengan tabel JP per kelas), CP, asesmen, dan tiga halaman kokurikuler ditulis ulang dari sumber.
- Halaman modul ajar menjadi "Perencanaan Pembelajaran (RPP atau Modul Ajar)"; URL-nya tetap `/administrasi/modul-ajar`.
- Halaman pembelajaran mendalam ditulis ulang; URL-nya tetap `/strategi-metode/deep-learning`.
- Halaman regulasi memuat nomor dan tahun setiap aturan.
- Halaman platform memakai Rumah Pendidikan, Ruang GTK, dan SIKN.
- Halaman Bahasa Inggris: Fase A dihapus, ringkasan CP Fase B dan C diambil dari S5.
- FAQ: pertanyaan soal P5 dan jumlah tema diganti; ditambah pertanyaan soal Bahasa Inggris, Koding dan KA, serta rapor kokurikuler.
- Klaim "pemerintah meniadakan ranking di rapor" dihapus dari halaman rapor dan FAQ karena tidak ditemukan di sumber.
- Sebutan "Kurikulum Merdeka", "P5", "PMM", dan "asesmen diagnostik" di halaman lain disesuaikan.

Yang belum dikerjakan:

- Koding dan KA serta Gerakan 7 Kebiasaan Anak Indonesia Hebat baru dijelaskan di halaman struktur, kokurikuler, dan FAQ; belum punya halaman sendiri.
- Penyeragaman istilah "murid" (temuan D) baru diterapkan di halaman yang ditulis ulang.
- Ringkasan CP tujuh mapel lain di `5.materi-bahan-ajar` belum dicocokkan dengan S5 dan S13.
- Tautan `rumah.pendidikan.go.id` dan tautan lama berdomain `kemdikbud.go.id` di halaman Link Resmi belum diverifikasi; sumber tidak memuat URL platform.
- Langkah "Pilih menu Kurikulum Merdeka" di halaman Buku Digital dibiarkan karena merujuk nama menu di situs SIBI, yang belum dicek.
- Halaman beranda (`content/index.md`) masih berisi teks bawaan template.