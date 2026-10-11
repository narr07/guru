import { z } from 'zod'

export default defineMcpPrompt({
  description: 'Membantu guru merancang kegiatan kokurikuler SD.',
  inputSchema: {
    tema: z.string().describe('Tema kegiatan (contoh: Gaya hidup berkelanjutan, Generasi sehat dan bugar, Peduli dan berbagi)'),
    fase: z.string().describe('Fase/Kelas (contoh: Fase A - Kelas 1 & 2, Fase B - Kelas 3 & 4, Fase C - Kelas 5 & 6)'),
    judulKegiatan: z.string().describe('Judul atau fokus kegiatan (contoh: "Sampahku Tanggung Jawabku")')
  },
  handler: async ({ tema, fase, judulKegiatan }) => {
    return {
      messages: [
        {
          role: 'user',
          content: {
            type: 'text',
            text: `Saya ingin merancang kegiatan kokurikuler dengan tema "${tema}" untuk ${fase} dengan judul/fokus kegiatan "${judulKegiatan}".
Silakan cari referensi panduan kokurikuler dan contoh kegiatan di dokumentasi website (halaman "/kurikulum/kokurikuler/panduan-umum" atau "/kurikulum/kokurikuler/contoh-tema-kegiatan").
Setelah membaca dokumentasi tersebut, bantu saya merancang draf rencana kegiatan yang mencakup:
1. Dimensi profil lulusan yang disasar dan bentuk kegiatannya (pembelajaran kolaboratif lintas disiplin ilmu, Gerakan 7 Kebiasaan Anak Indonesia Hebat, atau cara lainnya).
2. Tujuan pembelajaran kokurikuler, mata pelajaran yang terlibat, dan alokasi JP.
3. Alur kegiatan dari awal sampai refleksi.
4. Asesmen formatif dan sumatif berupa rubrik, serta contoh deskripsi untuk kolom kokurikuler di rapor.`
          }
        }
      ]
    }
  }
})
