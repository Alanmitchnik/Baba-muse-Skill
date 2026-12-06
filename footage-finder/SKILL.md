---
name: footage-finder
description: Mencari dan mengunduh footage video stock gratis berlisensi (Pexels dan Pixabay lewat API resmi) untuk bahan klip musik, montage, lyric video, dan konten faceless. Mencatat sumber, penulis, dan lisensi tiap footage ke footage-log.csv, serta mencegah footage yang sama dipakai dua kali. WAJIB dipakai setiap kali Baba butuh bahan visual/footage/b-roll dari luar, "cari footage", "bahan video", "stock video", storyboard sudah jadi dan butuh shot, atau campaign musik yang mengharuskan konten orisinal tanpa footage artis. JANGAN dipakai untuk mengambil video dari TikTok, Instagram, YouTube, atau akun orang lain.
---

# footage-finder

Pencari footage stock untuk clipper musik. Hanya memakai API resmi Pexels dan
Pixabay. Tidak ada scraping, tidak ada unduhan dari media sosial.

## Aturan keras

1. Sumber footage HANYA Pexels dan Pixabay lewat script ini. Dilarang mengambil
   video dari TikTok, Instagram, YouTube, X, atau akun siapa pun.
2. API key dibaca dari environment atau `~/.ai-clipping/.env`. Jangan pernah
   menampilkan, mencetak, atau menyalin key ke chat, log, atau file lain.
3. Setiap footage yang diunduh WAJIB tercatat di `~/.ai-clipping/footage-log.csv`
   (script melakukannya otomatis). Jangan hapus baris log.
4. Jangan pakai footage yang sama di dua video berbeda. Script otomatis melewati
   footage yang sudah ada di log. Jangan pakai `--allow-repeat` tanpa izin Baba.
5. Hindari footage yang memperlihatkan wajah orang yang bisa dikenali dalam
   konteks yang menyiratkan dukungan terhadap produk/artis, dan footage dengan
   logo atau merek jelas. Pilih shot suasana: tangan, siluet, kota, hujan, jendela.
6. Footage hanyalah bahan visual. Audio tetap hanya sound resmi campaign. Jangan
   pernah mengunduh musik atau SFX dari sumber ini.
7. Lisensi di log hanya ringkasan. Kalau Baba ragu soal satu footage, buka
   `page_url`-nya dan baca lisensi di halaman sumber.

## Setup (sekali)

1. Baba mendaftar API key gratis:
   - Pexels: https://www.pexels.com/api
   - Pixabay: https://pixabay.com/api/docs
2. Simpan di `~/.ai-clipping/.env` (jangan dibagikan ke siapa pun):

```
PEXELS_API_KEY=isi_key_pexels
PIXABAY_API_KEY=isi_key_pixabay
```

3. Cek script jalan: `python3 scripts/footage_search.py --help`
   (hanya butuh Python standar, tanpa pip install).

Satu key saja sudah cukup. Provider yang key-nya tidak ada akan dilewati.

## Cara pakai

Cari saja (tanpa unduh), lihat kandidat dulu:

```
python3 scripts/footage_search.py --query "rain window night" --count 5
```

Cari dan unduh ke folder footage:

```
python3 scripts/footage_search.py --query "city lights bokeh" \
  --orientation portrait --min-duration 4 --max-duration 20 \
  --count 3 --download ~/.ai-clipping/footage
```

Opsi penting:

| Opsi | Fungsi |
|---|---|
| `--provider pexels\|pixabay\|both` | sumber (default both) |
| `--orientation portrait\|landscape\|any` | default portrait (9:16) |
| `--min-duration`, `--max-duration` | batas durasi detik (default 3 dan 30) |
| `--count N` | jumlah hasil akhir |
| `--download DIR` | unduh mp4 ke folder, tulis log otomatis |
| `--log PATH` | lokasi footage-log.csv |
| `--allow-repeat` | izinkan footage yang pernah dipakai (butuh izin Baba) |

Output berupa JSON (provider, id, page_url, author, durasi, ukuran, lisensi,
path file). Kalau gagal atau hasilnya kosong, kata kunci dilonggarkan dulu
(lebih umum, bahasa Inggris), baru pindah provider.

## Alur untuk konsep video musik

1. Ambil storyboard dari skill `music-concept` (6-8 shot, satu kata kunci
   per shot).
2. Per shot, cari 3-5 kandidat dengan kata kunci Inggris pendek (2-4 kata).
   Pilih yang sesuai mood lagu dan seragam secara warna.
3. Unduh hanya kandidat terpilih (maksimal 2 footage per shot), bukan semuanya.
4. Cek tiap file: bisa diputar, orientasi benar, tidak ada watermark.
5. Serahkan folder footage ke `clip-polish` preset music untuk dipotong per beat,
   diberi lirik resmi, dan diseragamkan warnanya.
6. Laporkan ke Baba: daftar footage terpakai (id, penulis, link halaman) dan
   pastikan semuanya ada di footage-log.csv.

## Contoh kata kunci per mood

| Mood lagu | Kata kunci |
|---|---|
| Cinta delusional / obsesif | `phone waiting message`, `empty chair cafe`, `couple walking apart`, `hands almost touching` |
| Patah hati / melankolis | `rain window night`, `city night lights bokeh`, `lonely street lamp`, `train window rain` |
| Dreamy / romantis | `sunset silhouette`, `slow motion fabric wind`, `golden hour field`, `soft light curtain` |
| Hype / energik | `neon city night`, `dance silhouette`, `crowd lights`, `fast traffic light trails` |

## Kalau ada masalah

| Gejala | Tindakan |
|---|---|
| "tidak ada key" | Cek `~/.ai-clipping/.env`, nama variabelnya harus persis |
| Hasil kosong | Perlebar durasi, ganti ke `--orientation any`, atau kata kunci lebih umum |
| Error 429 / terlalu banyak permintaan | Tunggu beberapa menit, kurangi jumlah pencarian beruntun |
| Unduhan gagal | Coba lagi sekali, kalau tetap gagal ganti footage |
| File lanskap padahal butuh portrait | Pakai `--orientation any` lalu crop 9:16 di `clip-polish` |
