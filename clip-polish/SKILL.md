---
name: clip-polish
description: Poles klip pendek yang SUDAH dipotong supaya tidak terlihat jadul - hook 3 detik pertama, caption kata-per-kata dengan highlight, jump cut buang jeda, punch-in zoom, transisi, SFX, layout 9:16 dengan background blur, dan loudness audio. Punya 6 preset (talk, hype, cinematic, fun, music, motion-ui) yang dipilih otomatis sesuai niche; preset music khusus campaign musik (beat-sync, lyric caption, audio resmi campaign). WAJIB dipakai setiap kali Baba menyebut klip jadul, kurang hook, kurang transisi, caption polos, "rapikan klip", "poles klip", "bikin lebih menarik", campaign musik / lagu / artis, atau setiap kali klip hasil ai-clipping-skill / media-clipper / youtube-clipper-skill / autoclip sudah selesai dipotong dan siap diposting, walaupun Baba tidak minta eksplisit.
---

# clip-polish

Skill ini jalan SETELAH klip dipotong dan SEBELUM minta persetujuan posting.
Dia tidak mencari campaign, tidak memotong dari video panjang, dan tidak posting.
Tugasnya satu: mengubah klip mentah jadi klip yang terlihat modern.

## Aturan keras (menang atas preset apa pun)

1. Brief campaign (`campaign.json` / `checklist.md`) selalu menang. Kalau brief
   melarang efek, musik, atau teks tertentu, ikuti brief, bukan preset.
2. Jangan pakai trik speed-up, mirror, atau filter supaya satu edit terlihat
   seperti dua edit. Satu klip = satu edit per akun.
3. Jangan hapus atau tutupi watermark / logo / teks wajib dari campaign.
   Sisakan area aman: teks wajib (disclosure #ad) tampil 2-10 detik pertama,
   jangan ketimpa caption atau hook.
4. Jangan pakai musik atau SFX berhak cipta dari sumber tidak jelas.
   SFX dan musik tambahan hanya dari folder `~/.ai-clipping/sfx/` dan
   `~/.ai-clipping/music/` yang Baba isi sendiri. Kalau folder kosong,
   lewati SFX / musik dan bilang ke Baba. Jangan download sendiri.
   PENGECUALIAN campaign musik (preset music): audio yang dipakai HANYA
   audio resmi dari campaign (file / sound yang disediakan brief). Jangan
   tambah SFX atau musik lain di atasnya, jangan ganti lagu, jangan upload
   lagu dari sumber lain. Kalau audio campaign tidak ada, berhenti dan tanya Baba.
5. Cerita klip harus tetap utuh. Jump cut cuma buang jeda dan "eee/anu",
   bukan memotong makna.
6. Jangan auto-post. Output akhir selalu ditunjukkan ke Baba untuk disetujui.

## Input yang dibutuhkan

- `clip.mp4` (klip yang sudah dipotong)
- `campaign.json` (kalau ada): aturan brief
- Niche / jenis konten (kalau tidak diberi, tentukan dari transkrip)

Semua script Python dijalankan dengan `~/workspace/clipper-venv/bin/python`.
ffmpeg dipakai dengan libx264 dan libass (sudah terpasang).

## Alur (urut, jangan dilompat)

### 1. Transkrip tingkat kata

```python
from faster_whisper import WhisperModel
m = WhisperModel("base", device="cpu", compute_type="int8")
segs, _ = m.transcribe("clip.mp4", word_timestamps=True, vad_filter=True)
words = [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]
```

Simpan ke `words.json`. Ini jadi dasar jump cut, caption, dan zoom.

### 2. Pilih preset otomatis

Baca transkrip + judul sumber, tentukan niche dan mood, lalu pilih:

| Preset | Dipakai untuk | Caption | Zoom | Transisi | SFX | Musik |
|---|---|---|---|---|---|---|
| talk | podcast, bisnis, edukasi, motivasi, interview | Putih tebal, kata aktif kuning, outline hitam, ukuran 78 | 100% ke 108%, ganti tiap kalimat | cut bersih, xfade 0.15s di ganti topik | minimal (pop kecil di hook) | tidak ada |
| hype | gaming, olahraga, reaction, kripto, berita panas | Tebal, kata aktif warna terang (kuning/hijau/merah), ukuran 84 | 100% ke 115%, tiap 2-3 detik | glitch / shake / slide cepat 0.2s | ramai (whoosh, hit) | musik energik pelan |
| cinematic | storytelling, motivasi emosional, travel, inspirasi | Putih tipis rapi, ukuran 64, posisi agak tinggi | zoom lambat 100% ke 106% sepanjang klip | fade / dissolve 0.4s | whoosh halus | ambient pelan |
| fun | komedi, meme, drama, random lucu | Gaya meme, kata aktif warna-warni, ukuran 80, emoji pada kata kunci | punch-in cepat di punchline | jump cut rapat, slide | pop / boing / sfx lucu | opsional |
| music | campaign musik: lagu, artis, label, MV, live, lyric edit | Lirik sinkron, 2-4 kata per baris, kata aktif highlight, ukuran 70, tanpa huruf kapital paksa jika gaya artis santai | zoom di beat kuat / drop, 100% ke 112% | cut jatuh tepat di beat, flash putih 2 frame di drop, fade halus di bait pelan | TIDAK ADA tambahan (audio resmi campaign saja) | audio campaign itu sendiri |
| motion-ui | konten faceless bergaya motion graphics: lirik tipografi tebal, kartu chat/notifikasi, layar gelap bergantian dengan footage (bisa digabung dengan music) | Sans-serif tebal putih, kata emosional kuning #FFC107, pop 0.2 dtk, 2-4 kata | 100% ke 108% pelan pada footage | ganti layout tiap 2-4 dtk, fade/slide 0.2 dtk | ikuti preset music (audio resmi saja) | audio campaign |

Kalau campaign bertema musik / lagu / artis, SELALU pakai preset music.
Untuk gaya motion graphics (referensi Baba), pakai motion-ui DI ATAS preset music: aturan audio dan lirik preset music tetap berlaku.
Kalau ragu antara dua preset lain, pakai talk (paling aman dan paling laku).
Catat preset terpilih + alasan 1 baris di `polish_plan.md`.

### 3. Hook 3 detik pertama

- Cari 1 kalimat paling kuat di klip (angka mengejutkan, klaim berani,
  pertanyaan, konflik). Boleh minta bantuan skill `pembuat-naskah`.
- Tampilkan teks hook besar di layar detik 0-3 (maksimal 8 kata, huruf besar
  tebal, di tengah atas).
- Klip harus mulai langsung di momen kuat, tanpa intro "halo guys".
- Cold open (ulang 1-2 detik kalimat puncak di awal) hanya kalau cerita
  tetap utuh. Tandai di `polish_plan.md` supaya Baba bisa menolaknya.

### 4. Jump cut (buang jeda)

Dari `words.json`, buang jeda antar kata yang lebih panjang dari 0.35 detik
dan buang filler jelas ("eee", "anu", "hmm"). Sisakan padding 0.08 detik.
Hitung ulang timestamp kata setelah dipotong (offset kumulatif), karena
caption harus memakai waktu baru.

```python
def keep_ranges(words, gap=0.35, pad=0.08):
    r, s, e = [], None, None
    for a, b, _ in words:
        if s is None: s, e = a, b
        elif a - e > gap: r.append((max(0, s-pad), e+pad)); s, e = a, b
        else: e = b
    r.append((max(0, s-pad), e+pad))
    return r
```

Potong dengan filter_complex (`trim` + `atrim` per range, lalu `concat`).
Beri `afade` 20 ms di tiap sambungan supaya tidak ada bunyi klik.

### 5. Layout 9:16 dengan background blur

Kalau sumber sudah vertikal 9:16, lewati. Kalau tidak:

```
[0:v]split=2[bg][fg];
[bg]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:5[bgb];
[fg]scale=1080:-2[fgs];
[bgb][fgs]overlay=(W-w)/2:(H-h)/2
```

### 6. Caption dinamis (ASS)

Kelompokkan kata jadi potongan maksimal 3 kata. Tiap kata aktif diberi warna
highlight lewat override `{\c&H00FFFF&}` (format BGR). Tulis ke `caption.ass`:

```python
def t(x):
    h=int(x//3600); m=int(x%3600//60); s=x%60
    return f"{h}:{m:02d}:{s:05.2f}"

def build_ass(words, style):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,Bold,Outline,Shadow,Alignment,MarginV
Style: Cap,{style['font']},{style['size']},&H00FFFFFF,&H00000000,1,5,0,2,{style['marginv']}

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
    ev = []
    for i in range(0, len(words), 3):
        grp = words[i:i+3]
        for k, (a, b, w) in enumerate(grp):
            txt = " ".join(
                (f"{{\\c{style['hl']}}}{x[2].upper()}{{\\c&HFFFFFF&}}" if j == k else x[2].upper())
                for j, x in enumerate(grp))
            end = grp[k+1][0] if k+1 < len(grp) else b
            ev.append(f"Dialogue: 0,{t(a)},{t(end)},Cap,,,,,,{txt}")
    return head + "\n".join(ev)
```

Posisi caption: tengah-bawah (alignment 2, marginv sekitar 560) supaya tidak
ketimpa UI TikTok / Reels. Jangan taruh caption di 150 piksel paling bawah.
Font: pakai font tebal yang terpasang (cek `fc-list`); kalau tidak ada,
pakai DejaVu Sans Bold.

### 7. Punch-in zoom

Bagi klip di batas kalimat. Segmen bernomor ganjil zoom 100%, genap zoom
sesuai preset. Pada foreground:

```
scale=iw*1.08:-1,crop=1080:ih/1.08
```

Zoom jangan memotong wajah atau teks wajib. Untuk preset cinematic, pakai
satu zoom lambat sepanjang klip (`zoompan` atau scale bertahap per segmen).

### 8. Transisi

Pasang hanya di pergantian topik, bukan di tiap kalimat.
Pakai `xfade` (contoh `transition=slideleft:duration=0.2:offset=...`).
Pilihan: fade, dissolve, slideleft, zoomin, pixelize. Maksimal 1 transisi
per 8-10 detik, kalau lebih terlihat norak.

### 9. Audio

- SFX (kalau folder ada isinya): pop kecil di hook, whoosh di transisi.
  Volume SFX -12 dB dari suara, maksimal 1 SFX per 3 detik.
- Musik (kalau ada dan preset mengizinkan): volume -22 dB, ducking saat
  orang bicara.
- Terakhir normalisasi: `loudnorm=I=-14:TP=-1.5:LRA=11`.

### 10. Render dan QC

```
ffmpeg -i joined.mp4 -vf "ass=caption.ass" -c:v libx264 -preset medium \
  -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart polished.mp4
```

Cek sebelum menunjukkan ke Baba:

- [ ] Resolusi 1080x1920, durasi sesuai batas campaign
- [ ] Hook muncul di detik 0-3 dan terbaca
- [ ] Caption tidak keluar layar dan tidak ketimpa teks wajib
- [ ] Teks disclosure wajib campaign tetap terlihat 2-10 detik pertama
- [ ] Tidak ada bunyi klik di sambungan, suara tidak pecah
- [ ] Cerita tetap utuh
- [ ] Tidak ada watermark platform lain

## Preset music (khusus campaign musik)

Pakai alur 1-10 di atas, dengan perubahan ini:

**Audio.** Pakai audio resmi dari campaign, tanpa SFX / musik tambahan.
Kalau campaign mewajibkan "use this sound" di platform, klip tetap
diedit dengan audio yang sama lalu pada saat posting Baba pilih sound
resmi itu. Jangan pernah membuang atau menggeser audio aslinya.

**Hook (detik 0-3).** Mulai dari bagian paling kuat: reff, drop, atau
baris lirik paling ikonik. Teks hook cukup pendek (maksimal 5 kata, misal
pertanyaan atau reaksi), jangan menutupi wajah artis atau judul lagu.

**Deteksi beat (tanpa library tambahan, hanya numpy + ffmpeg):**

```python
import subprocess, numpy as np
subprocess.run(["ffmpeg","-y","-i","clip.mp4","-ac","1","-ar","22050",
                "-f","f32le","audio.raw"],check=True,capture_output=True)
y = np.fromfile("audio.raw", dtype="float32")
hop, win = 512, 1024
frames = np.lib.stride_tricks.sliding_window_view(y, win)[::hop]
spec = np.abs(np.fft.rfft(frames * np.hanning(win), axis=1))
flux = np.maximum(0, np.diff(spec, axis=0)).sum(axis=1)
flux = (flux - flux.mean()) / (flux.std() + 1e-9)
sr_frame = 22050 / hop
peaks = [i for i in range(2, len(flux)-2)
         if flux[i] > 1.2 and flux[i] == flux[i-2:i+3].max()]
beats = [round(i / sr_frame, 3) for i in peaks]   # detik
```

Pilih beat yang kuat (flux tinggi) sebagai titik potong dan titik zoom.
Jangan memotong tiap beat, cukup tiap 2-4 beat supaya tidak kacau.
Kalau beat tidak terdeteksi jelas, potong per frasa lirik saja.

**Lirik.**
1. Pakai lirik resmi dari brief / file campaign kalau ada.
2. Kalau tidak ada, transkrip dengan faster-whisper tanpa filter VAD
   (`vad_filter=False`, `word_timestamps=True`). Transkrip lagu sering
   salah, jadi tampilkan hasilnya ke Baba untuk dikoreksi sebelum render.
3. Satu baris lirik per layar (2-4 kata), kata yang sedang dinyanyikan
   di-highlight. Posisi di tengah, jangan menutupi UI platform.
4. Jangan menulis lirik dari ingatan. Hanya dari brief atau hasil transkrip.

**Jump cut: JANGAN** buang jeda seperti preset talk. Audio lagu harus
utuh dan berurutan. Potongan hanya di visual (ganti shot) mengikuti beat,
audionya tidak boleh dipotong atau diloncati.

**Visual.** Pakai hanya footage dari campaign (MV, studio, live, cover).
Ganti shot tiap 2-4 beat, zoom 100% ke 112% di beat kuat, flash putih
2 frame di drop. Kalau footage cuma satu shot panjang, variasikan dengan
zoom dan crop berbeda, bukan trik mirror / speed.

**Cek tambahan sebelum tunjukkan ke Baba:**

- [ ] Audio identik dengan audio campaign (tidak dipotong, tidak digeser)
- [ ] Hashtag lagu, tag akun artis, dan durasi sesuai brief
- [ ] Lirik sudah dikoreksi Baba (kalau dari transkrip)
- [ ] Tidak ada SFX / musik tambahan di atas lagu

## Preset motion-ui (gaya motion graphics bersih)

Gaya: gelap, satu warna aksen, tipografi tebal, kartu ala aplikasi. Dipakai
bersama preset music untuk campaign musik faceless. Semua aturan preset
music (audio resmi saja, lirik dari file resmi, tanpa #ad / watermark
permanen) TETAP berlaku.

**Token desain (pakai ini di semua elemen):**

| Token | Nilai |
|---|---|
| Latar gelap | `#0B0B0D` (hitam hangat), footage digelapkan 10-15% |
| Aksen (satu warna saja) | kuning `#FFC107` |
| Teks | putih `#FFFFFF`, kata kunci emosional aksen kuning |
| Font | Poppins / Montserrat ExtraBold; cadangan DejaVu Sans Bold |
| Kartu | rounded 36px, isi `rgba(24,24,28,0.88)`, garis tipis putih 15% |
| Animasi masuk | pop 0.2 dtk (80% ke 100%) + fade; keluar fade 0.15 dtk |

**Ritme layout (jangan diam lebih dari 4 detik):**
1. Footage penuh + lirik tebal (2-4 dtk)
2. Layar gelap + kartu UI (chat, notifikasi, centang) + 1 kalimat (2-3 dtk)
3. Footage lagi dengan zoom pelan 100% ke 108%
4. Ulangi, naikkan intensitas menuju puncak lagu

**Lirik animasi (ASS):** tambahkan tag animasi pada Dialogue, contoh:

```
{\fad(100,80)\fscx82\fscy82\t(0,180,\fscx100\fscy100)}KATA {\c&H07C1FF&}KUNCI{\c&HFFFFFF&}
```

(`&H07C1FF&` = kuning #FFC107 dalam format BGR ASS.)

**Kartu UI dengan Pillow, lalu overlay:**

```python
from PIL import Image, ImageDraw, ImageFont
def card(text, out, w=760, h=170, accent=(255,193,7),
         font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
    S = 2
    im = Image.new("RGBA", (w*S, h*S), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,w*S-1,h*S-1), 36*S, fill=(24,24,28,225),
                        outline=(255,255,255,40), width=2*S)
    d.text((40*S, h*S//2), text, font=ImageFont.truetype(font, 40*S),
           fill=(255,255,255,255), anchor="lm")
    d.ellipse((w*S-70*S, h*S//2-10*S, w*S-50*S, h*S//2+10*S), fill=accent+(255,))
    im.resize((w, h), Image.LANCZOS).save(out)
```

Tampilkan kartu antara detik a dan b:

```
ffmpeg -i base.mp4 -loop 1 -i card1.png -filter_complex \
"[1:v]format=rgba,fade=in:st=0:d=0.2:alpha=1[c];\
 [0:v][c]overlay=(W-w)/2:H*0.30:enable='between(t,3,6)':shortest=1" ...
```

Isi kartu adalah teks fiksi generik (contoh: "Typing...", "Dibaca 21.04",
"Kamu: aku tahu kok"). Jangan pakai nama, nomor, atau pesan orang nyata.
Kalau kartu memuat baris lirik, ambil dari file lirik resmi.

**Batasan jujur:** animasi kaca/blur dan transisi rumit lebih mudah di CapCut.
Buat versi dasar di ffmpeg (teks tebal, layar gelap bergantian, kartu
statis, zoom pelan), lalu Baba bisa menyempurnakan di CapCut.

**Cek tambahan:**

- [ ] Hanya satu warna aksen di seluruh video
- [ ] Tidak ada layar diam lebih dari 4 detik
- [ ] Teks aman dari UI platform (jauh dari tepi bawah dan kanan)
- [ ] Kartu tidak menutupi momen puncak visual
- [ ] Tidak ada teks atau elemen yang disalin dari video referensi

## Output ke Baba

Tampilkan: path `polished.mp4`, preset yang dipakai + alasan, daftar efek
yang dipasang, dan apa yang dilewati (misalnya SFX karena folder kosong).
Lalu tunggu persetujuan Baba sebelum lanjut ke langkah posting di skill
`clipper`.

## Kalau hasil masih terasa jadul

Urutan perbaikan paling berpengaruh: (1) hook lebih kuat, (2) caption lebih
besar dan kata aktif lebih kontras, (3) jeda lebih rapat, (4) zoom lebih
sering, (5) baru SFX dan transisi. Ubah satu hal per percobaan supaya
kelihatan mana yang berpengaruh.
