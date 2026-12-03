# Tone Lab Guitars, laman web

Laman satu muka surat (HTML, CSS dan JS dalam satu fail), tanpa build step. Struktur sama macam Zai Gitar.

```
public/
  index.html      halaman utama
  assets/         logo, klip video (H.264, autoplay), poster, gambar Awish, favicon
src/body.html     sumber halaman; jalankan `python3 build.py` untuk jana public/index.html
```

## Cuba di komputer
```
cd public && python3 -m http.server 8000
```

## Deploy (Cloudflare Pages, sama macam Zai Gitar)
Build command kosong, output directory `public`.

## Video autoplay
Klip asal dari telefon ialah HEVC (H.265), yang banyak pelayar Android/Chrome tak boleh main.
Klip di sini sudah ditukar ke H.264, 540x960, faststart, ~4 MB, dan dimainkan `autoplay muted loop playsinline`.
Jika telefon dalam Low Power Mode menyekat autoplay, butang "Main video" muncul sebagai sandaran.

## Masih placeholder
- Waktu operasi ialah dummy (ditanda dalam laman).
- Alamat penuh: hanya "Setapak, Kuala Lumpur".
- Alamat live: https://tonelabguitars.haziqhazriibrahim.workers.dev (og:url, og:image dan canonical dalam build.py). Tukar di build.py jika guna domain sendiri.
