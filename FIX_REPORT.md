# FIX REPORT — news-image-20261127

**Entry:** "Sum up 27 November's world news in one image" (`news-image-20261127`, $100 total)
**Fixed:** 27 Nov 2026, ~09:20 WIB — atas TEST_REPORT.md (verdict BERSIH, 0 KRITIS/SEDANG, 6 KECIL).
**Basis:** commit builder `7953731a318048c66a5c685ebd5fec1cf22b751d`.

## Perubahan

1. **README.md — 3 badge live make.fun di bagian atas** (KECIL-6, checklist pra-submit).
   Badge `news-image-20261127` (bounty), `rank` dan `reward` untuk
   `financehubmanager/news-image-20261127`, plus sub-line "Entered on
   make.fun". Disalin persis dari pola yang diminta.
2. **Fakta Kuwait diperbarui** (KECIL-2) — `draw.py`, ringkasan baris Kuwait:
   - Lama: "Four hurt by falling debris; flights across the Gulf corridor diverted."
   - Baru: "Four hurt by falling debris; two later died. Flights across the Gulf corridor diverted."
   - Sesuai Reuters (2 dari 4 korban — teknisi Italia Rheinmetall — kemudian meninggal).
   - Ringkasan baru tetap 2 baris (diukur dengan `wrap()`: baris 1 selebar 808 px,
     baris 2 "corridor diverted." 218 px, batas 860 px) — tidak ada pemotongan,
     tidak ada teks bertumpuk. README butir 4 diselaraskan dengan kalimat baru.
3. **Footer baris kedua dicerahkan** (KECIL-3) — `draw.py`: warna baru
   `GOLD_LIGHT = (255, 214, 90)` menggantikan `GOLD = (233, 163, 25)` hanya
   untuk baris "Ukraine says N. Korea halted missile aid to Russia".
   Kata-kata tidak berubah; garis emas dan "THE WORLD TODAY" tetap GOLD lama.

## Yang TIDAK diubah (sesuai instruksi)

- Headline "UK MIGRATION AT 30-YEAR LOW" (pembulatan wajar, KECIL-4).
- Framing NZ "holds the keys to government" (sesuai WSJ/AP, KECIL-5).
- Selisih satu hari cerita 2–5 (pola koran pagi, KECIL-1).
- Desain besar, ikon, dan semua cerita lain.

## Verifikasi setelah perbaikan

- `python3 draw.py` dari nol → `entry.png` baru: **1024×1024, RGB,
  130.459 byte** (≤ 1 MiB), sha256
  `740dd62f20e80d50dea4e0a53003b4957ea969b56bddecfca31f237c5fe9df95`
  (sebelumnya 128.208 byte,
  `6658729612af726748c2383a466da14dceec2d003805253d11c71b877c802bef`).
- `main.py` dijalankan 2× (`MAKEFUN_OUTPUT_DIR=/tmp/fx1`, `/tmp/fx2`):
  kedua output **byte-identical** satu sama lain dan dengan `entry.png`
  (sha256 sama di atas).
- PNG valid (`PIL verify()` + re-open), 1024×1024, RGB.
- Inspeksi visual ukuran penuh: ringkasan Kuwait 2 baris utuh, tidak ada
  teks bertumpuk/terpotong di baris mana pun; footer baris kedua kini
  kuning lebih terang dan jelas lebih kontras di atas navy.
- Downscale 300×300: tanggal dan kelima headline tetap terbaca jelas;
  footer baris kedua lebih mudah dibaca dibanding versi builder
  (tetap teks terkecil di gambar, tapi kontrasnya naik nyata).

## Files diubah

- `README.md` (badge + butir Kuwait), `draw.py` (ringkasan Kuwait +
  `GOLD_LIGHT`), `entry.png` (render ulang), `FIX_REPORT.md` (baru).
- Commit lokal saja; tidak ada push, submit, atau repo GitHub dibuat.
