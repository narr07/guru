import { z } from 'zod'

export default defineMcpPrompt({
  description: 'Membantu guru menyusun perencanaan pembelajaran (RPP atau modul ajar) untuk SD.',
  inputSchema: {
    mataPelajaran: z.string().describe('Mata pelajaran (contoh: Matematika, IPAS, Bahasa Indonesia)'),
    kelas: z.string().describe('Kelas di SD (contoh: Kelas 1, Kelas 4)'),
    topik: z.string().describe('Topik atau materi pokok yang ingin diajarkan')
  },
  handler: async ({ mataPelajaran, kelas, topik }) => {
    return {
      messages: [
        {
          role: 'user',
          content: {
            type: 'text',
            text: `Tolong bantu saya menyusun draf perencanaan pembelajaran (modul ajar) untuk pelajaran ${mataPelajaran} di ${kelas} dengan topik "${topik}".
Pertama, silakan gunakan tool \`list-pages\` atau \`get-page\` untuk mencari panduan penyusunan perencanaan pembelajaran di "/administrasi/modul-ajar", pembelajaran mendalam di "/strategi-metode/deep-learning", atau materi terkait di "/materi-bahan-ajar" di dokumentasi website.
Setelah membaca panduannya, susunlah perencanaan tersebut lengkap dengan:
1. Komponen wajib: Tujuan Pembelajaran, Langkah Pembelajaran, dan Asesmen (formatif dan sumatif, beserta kriteria ketercapaian tujuan pembelajaran).
2. Pelengkap: Identitas, Dimensi Profil Lulusan yang dikuatkan, Pertanyaan Pemantik, Sarana Prasarana.
3. Lampiran: Lembar Kerja Peserta Didik (LKPD) dan Bahan Bacaan.
Pastikan langkah pembelajarannya memberi murid pengalaman memahami, mengaplikasi, dan merefleksi, serta berkesadaran, bermakna, dan menggembirakan.`
          }
        }
      ]
    }
  }
})
