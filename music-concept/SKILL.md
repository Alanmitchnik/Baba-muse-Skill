---
name: music-concept
description: Mengubah brief campaign musik + lirik resmi menjadi KONSEP video orisinal berupa storyboard 6-8 shot, kata kunci footage per shot, hook buatan sendiri, dan opsi caption. Menjaga konsep tetap nyambung dengan makna lagu (bukan footage random di bawah lagu), tidak mirip video sebelumnya, dan lolos aturan campaign. WAJIB dipakai setiap kali Baba mengerjakan campaign musik/lagu/artis (Content Rewards, Whop, dan sejenisnya), minta ide video, storyboard, konsep, "mau bikin video apa", atau sebelum footage-finder dan clip-polish dijalankan untuk campaign musik. Berhenti dan menunggu pilihan Baba sebelum lanjut ke tahap berikutnya.
---

# music-concept

Skill ini jalan PERTAMA di alur campaign musik, sebelum `footage-finder` dan
`clip-polish`. Tugasnya satu: menghasilkan konsep video yang benar-benar
berhubungan dengan makna lagu, lalu berhenti untuk dipilih Baba.

Alur campaign musik: **music-concept -> (Baba pilih) -> footage-finder ->
clip-polish (preset music) -> QC -> (Baba setuju) -> Baba posting.**

## Aturan keras

1. Lirik HANYA dari sumber resmi campaign (PDF/file lirik dari penyedia atau
   teks di brief). Jangan menulis, melengkapi, atau menebak lirik dari ingatan
   atau dari auto-subtitle. Kalau lirik resmi tidak ada, minta Baba.
2. Audio HANYA sound resmi campaign. Konsep tidak boleh bergantung pada
   musik atau SFX tambahan.
3. Hook harus kalimat buatan sendiri. Jangan pakai kalimat contoh dari brief
   mentah-mentah (banyak kreator lain akan memakainya), dan jangan memakai ulang
   hook dari video sebelumnya.
4. Satu konsep = satu video. Jangan menghasilkan banyak versi mirip dari
   konsep yang sama. Campaign menolak video yang hampir identik.
5. Musik harus jadi pusat ide. Uji dengan pertanyaan: "Kalau lagunya diganti
   lagu lain, apakah video ini masih berjalan sama persis?" Kalau ya, konsep
   ditolak dan diganti.
6. Visual harus diwujudkan dengan footage berlisensi (lewat `footage-finder`)
   atau footage buatan Baba sendiri. Jangan merencanakan shot yang butuh video
   dari akun media sosial orang lain atau footage artis kecuali Baba minta
   dan brief mengizinkannya.
7. Faceless: tidak ada shot yang mengharuskan Baba tampil di kamera, kecuali
   Baba sendiri yang meminta.
8. Jangan merancang konten yang menipu, mengklaim hal pribadi palsu secara
   serius, atau menyinggung orang nyata. Cerita fiksi atau relatable boleh,
   tapi jangan mengarang kisah seolah nyata dan sensitif.
9. Jangan auto-lanjut. Setelah menyerahkan konsep, BERHENTI dan tunggu Baba
   memilih.

## Input yang dibutuhkan

- `campaign.json` / `checklist.md` (aturan campaign dan bagian lagu yang
  dipilih)
- File lirik resmi (PDF atau teks)
- Durasi dan batas bagian lagu campaign (kalau belum jelas, tanya Baba)
- `~/.ai-clipping/concept-log.csv` (daftar konsep yang sudah dipakai)

## Alur

### 1. Baca dan ringkas

Tulis ringkasan 5 baris di `concept_notes.md`:

- Inti makna lagu (satu kalimat, dengan kata sendiri)
- Alur emosi dari awal ke akhir bagian lagu yang dipilih
  (misal: berharap, mulai sadar, menyangkal, bertahan, pasrah)
- Momen emosional terkuat dan perkiraan posisi detiknya (dari beat/lirik)
- Aturan campaign yang paling mudah membuat ditolak
- Konsep apa yang sudah pernah dipakai (dari concept-log.csv)

### 2. Pilih rute konsep

Pilih 2 rute berbeda dari yang diizinkan brief, misalnya:

- **Cerita / POV**: situasi relatable yang mengikuti alur emosi lagu
  (chat yang tidak dibalas, menunggu kabar, membela seseorang di depan teman)
- **Montage estetik**: rangkaian suasana yang bergerak mengikuti emosi lagu
- **Lyric-led**: tipografi lirik sebagai pusat, visual mendukung makna
- **Niche-native**: sudut pandang khas (fashion, film, anime-style visual,
  meme relatable) selama lagunya esensial

Kedua opsi harus terasa berbeda satu sama lain.

### 3. Susun storyboard (2 opsi)

Untuk tiap opsi, isi `templates/storyboard_template.md`:

- Judul konsep dan satu kalimat premis
- Hook (detik 0-3): visual + teks hook buatan sendiri (maksimal 8 kata)
- 6-8 shot: durasi tiap shot, isi visual, baris lirik yang jatuh di shot itu
  (sebut nomor baris dari file lirik resmi, jangan salin dari ingatan),
  emosi, dan 1-2 kata kunci footage (bahasa Inggris, 2-4 kata)
- Titik puncak: shot yang jatuh di momen lagu paling kuat
- Gaya grading warna (satu gaya seragam)
- 3 opsi caption (kata sendiri, memuat credit lagu dan tag artis sesuai
  aturan campaign) dan hashtag yang diwajibkan brief

Pedoman struktur untuk durasi sekitar 15-30 detik:

| Bagian | Waktu | Tujuan |
|---|---|---|
| Hook | 0-3 dtk | Penonton berhenti scroll; visual + teks kuat |
| Bangun | 3-10 dtk | Situasi dan emosi berkembang mengikuti lirik |
| Puncak | 10-20 dtk | Shot terkuat tepat di momen lagu terkuat |
| Penutup | 20-30 dtk | Resolusi atau pertanyaan yang bikin ingin menonton ulang |

Syarat teknis campaign (ambil dari campaign.json, contoh): durasi minimal,
lagu terdengar jelas minimal sekian detik, bagian lagu yang dipilih. Pastikan
panjang storyboard memenuhinya.

### 3b. Kerangka retention (wajib ada di tiap storyboard)

Algoritma platform pada dasarnya menyukai video yang ditonton sampai habis,
diputar ulang, disimpan, dan dibagikan. Jadi tiap storyboard harus punya
lima elemen ini (ringkasannya dari referensi gaya Baba):

1. **Hook (detik 0-3):** langsung tegang atau relatable, bukan intro.
2. **Curiosity gap:** jangan bocorkan semua jawabannya di awal. Tahan satu
   hal yang belum diketahui penonton (siapa yang chat, apa yang terjadi)
   dan bayar di bagian puncak lagu.
3. **Escalation:** tiap 3-5 detik tambah lapisan baru (sebuah fakta, konflik,
   atau emosi) supaya penonton selalu punya alasan baru untuk lanjut.
4. **Process (apa yang terjadi, lalu bagaimana bisa terjadi):** tunjukkan
   sebab-akibat lewat shot, bukan cuma hasilnya.
5. **Penutup yang memancing ulang:** akhir yang nyambung ke awal (loop),
   atau pertanyaan relatable yang bikin orang menyimpan, menyukai, dan
   berkomentar secara organik. Jangan meminta atau membeli interaksi.

Tulis tiap elemen di storyboard: hook jatuh di shot berapa, apa yang
ditahan (curiosity gap) dan di detik berapa dibayar, dan bagaimana eskalasi
naik per shot. Perasaan yang dituju penonton (sesuai brief): "aku pernah
di situ", lalu tegang, lalu lega atau pilu tepat di puncak lagu.

### 4. Uji kelayakan (self-check)

Beri tanda lulus/gagal untuk tiap konsep:

- [ ] Kalau lagu diganti, videonya jadi tidak masuk akal (musik esensial)
- [ ] Bukan "footage random di bawah lagu"
- [ ] Tidak butuh footage dari media sosial / akun orang lain
- [ ] Hook buatan sendiri, bukan contoh brief, bukan hook lama
- [ ] Tidak mirip konsep di concept-log.csv
- [ ] Memenuhi durasi dan bagian lagu campaign
- [ ] Kerangka retention lengkap (hook, curiosity gap, eskalasi, process, penutup memancing ulang)
- [ ] Caption memuat credit dan tag artis yang benar
- [ ] Faceless (kecuali Baba minta)
- [ ] Setiap shot bisa dicari di Pexels/Pixabay atau direkam Baba sendiri

Konsep yang gagal di salah satu poin harus diganti sebelum ditampilkan.

### 5. Serahkan ke Baba lalu BERHENTI

Tampilkan 2 opsi dalam bentuk ringkas (judul, premis, hook, daftar shot
singkat, kelebihan, risiko). Tanyakan satu hal: pilih opsi 1 atau 2 (atau
minta revisi). Jangan memulai pencarian footage sebelum Baba memilih.

### 6. Setelah Baba memilih

1. Simpan konsep terpilih ke `~/.ai-clipping/concept-log.csv`:
   `tanggal, campaign, judul_konsep, hook, rute, status`
2. Hasilkan `shotlist.json` berisi urutan shot, durasi, kata kunci footage,
   nomor baris lirik, dan gaya grading.
3. Serahkan ke `footage-finder` (cari footage per kata kunci), lalu ke
   `clip-polish` preset music.

## Contoh arah konsep (ilustrasi, bukan untuk disalin)

Untuk lagu bertema cinta yang menyangkal red flag, tanpa mengutip lirik:

- **Cerita POV "Pesan terakhir"**: shot-shot HP menyala di meja, notifikasi
  tak berbalas, hujan di jendela, gelas kopi yang mendingin, jalan malam
  sendirian. Alur: berharap, menunggu, sadar, tetap tinggal. Puncak jatuh di
  bagian lagu yang paling emosional.
- **Montage "Kursi kosong"**: dua cangkir, satu kursi kosong, tangan yang
  hampir bersentuhan, siluet berjalan menjauh lalu berbalik. Tipografi lirik
  tipis dan rapi sebagai pengikat.

Konsep ini hanya contoh bentuk. Konsep final harus dibuat dari lirik dan
alur emosi lagu campaign yang sedang dikerjakan.

## Kalau macet

| Masalah | Tindakan |
|---|---|
| Lirik resmi tidak ada | Berhenti, minta Baba kirim file lirik |
| Bagian lagu campaign tidak jelas | Berhenti, minta Baba cek file referensi / sound resmi di app |
| Semua konsep terasa mirip konsep lama | Ganti rute (cerita ke montage, dll.) dan sudut pandang |
| Footage yang dibutuhkan susah dicari | Ganti shot ke suasana yang lebih umum (hujan, kota, tangan, siluet) |
