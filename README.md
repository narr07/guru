# Portal Dokumentasi Guru SD

Situs dokumentasi untuk guru sekolah dasar: administrasi kelas, kurikulum, kokurikuler, asesmen, dan strategi mengajar. Isinya dicocokkan dengan regulasi dan panduan Kemendikdasmen.

Situs: <https://guru.permadi.dev>

## Teknologi

- [Nuxt](https://nuxt.com) 4 dengan [Nuxt Content](https://content.nuxt.com) dan [Nuxt UI](https://ui.nuxt.com)
- Basis data konten: Cloudflare D1 (binding `guru`)
- Hosting: Cloudflare Pages (preset Nitro `cloudflare_pages`)
- Penyuntingan konten: Nuxt Studio di rute `/guru`
- Pengelola paket: [Bun](https://bun.sh)

Butuh Node.js `^22.22.3`, `^24.15.0`, atau `>=26`.

## Menjalankan di lokal

```bash
bun install
bun run dev
```

Server pengembangan berjalan di `http://localhost:3000`.

Salin `.env.example` menjadi `.env` lalu isi nilainya. `NUXT_PUBLIC_SITE_URL` dipakai untuk URL kanonis dan gambar Open Graph.

## Perintah lain

| Perintah | Kegunaan |
| :--- | :--- |
| `bun run build` | Build produksi ke folder `dist/` |
| `bun run preview` | Pratinjau hasil build |
| `bun run lint` | Pemeriksaan ESLint |
| `bun run typecheck` | Pemeriksaan tipe |

Bila build berhenti dengan pesan `JavaScript heap out of memory`, naikkan batas memori Node, misalnya `NODE_OPTIONS=--max-old-space-size=8192`.

## Struktur

| Folder | Isi |
| :--- | :--- |
| `content/` | Halaman dokumentasi (Markdown). Angka di depan nama folder dan file menentukan urutan menu |
| `app/` | Tata letak, halaman, dan komponen |
| `server/routes/raw/` | Keluaran Markdown mentah setiap halaman (`/raw/<path>.md`) |
| `server/mcp/` | Tool dan prompt untuk server MCP |

## Menulis konten

Setiap halaman diawali frontmatter `title` dan `description`. Klaim tentang kurikulum harus dapat dirujuk ke regulasi; daftar rujukannya ada di halaman [Peraturan & Juknis](content/91.sumber-daya-referensi/2.peraturan-juknis.md), dan catatan pemeriksaan terakhir ada di [laporan-analisis-konten.md](laporan-analisis-konten.md).

Bila URL halaman berubah, tambahkan pengalihan dari URL lama di `routeRules` pada `nuxt.config.ts`.

## Lisensi

[MIT](LICENSE)
