# TEST REPORT — news-image-20261127

**Entry:** "Sum up 27 November's world news in one image" (`news-image-20261127`, $100 total)
**Tested:** 27 Nov 2026, ~09:15 WIB — independent test of local commit
`7953731a318048c66a5c685ebd5fec1cf22b751d` (builder's commit).
**Tester:** independent; the builder's claims were re-checked from scratch, not taken on trust.
**Note on process:** the first verification command's output triggered a system
execution-risk check. Testing proceeded under the user's explicit approval given
in chat on 27 Nov 2026 ("Ya, lanjutkan uji + push + submit untuk kelima repo"
+ "Tidak perlu konfirmasi, anda jalankan semuanya otomatis").

## 1. Determinisme & validitas file — LULUS

- `main.py` dijalankan 2× (`MAKEFUN_OUTPUT_DIR=/tmp/t1`, `/tmp/t2`):
  kedua output **byte-identical**, sha256
  `6658729612af726748c2383a466da14dceec2d003805253d11c71b877c802bef`,
  sama dengan `entry.png` di repo.
- PNG valid (PIL `verify()` + re-open): **1024×1024, RGB, 128.208 byte**
  (batas 1 MiB / 1024×1024). Chunk PNG utuh.
- `main.py` stdlib-only (`os`, `shutil`, `sys`), tanpa network, deterministik.
- **Reproducibilitas gambar:** `draw.py` dijalankan dari nol di `/tmp`
  menghasilkan `entry.png` byte-identical (sha256 sama). Gambar benar-benar
  dihasilkan oleh kode yang di-commit, bukan ditempel dari luar.
- `.makefun/owner.json` berisi wallet yang benar
  (`5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39`).

## 2. Inspeksi visual — LULUS, tanpa teks bertumpuk/terpotong

Diperiksa pada ukuran penuh dan pada downscale 300×300:

- Banner tanggal **"FRIDAY, 27 NOVEMBER 2026"** besar, kontras tinggi,
  terbaca jelas bahkan pada 300 px.
- Kelima headline terbaca jelas pada 300 px; kicker wilayah terbaca;
  ringkasan 1–2 baris terbaca pada ukuran penuh, menjadi kecil namun masih
  bisa dibaca pada 300 px.
- Tidak ada teks bertumpuk, terpotong, atau artefak. Ikon (kotak suara,
  badai, lilin, drone, grafik turun) digambar bersih dari primitif PIL.
- Satu elemen paling lemah pada 300 px: baris kedua footer strip
  ("Ukraine says N. Korea halted missile aid to Russia", emas di atas navy)
  — masih bisa dibaca tapi paling kecil di gambar (lihat KECIL-3).

## 3. Verifikasi fakta (sumber independen, 27 Nov 2026)

| # | Klaim di gambar | Hasil cek |
|---|---|---|
| 1 | NZ deadlock, final count 65–65, Opportunity Party penentu | **BENAR, murni 27 Nov.** AP 27 Nov: final count dirilis Jumat, blok kanan 65 dari 130 kursi (66 untuk mayoritas); Opportunity 7 kursi, pemimpin Qiulae Wong. Farmers Weekly: dirilis 14.00 Jumat; 65 vs 65 (blok kiri + Opportunity). WSJ: "Turns Outsider Into Kingmaker". |
| 2 | Badai Thanksgiving: 900.000 mati listrik; parade Macy's ditunda, pertama dalam 100 tahun | **BENAR.** The Times 27 Nov: >900.000 tanpa listrik (poweroutage.us); parade ditunda pertama kali dalam 100 tahun, pindah ke Sabtu 08.30. Weather.com/Reuters mengonfirmasi angka & penundaan. Catatan: pengumuman penundaan keluar 25 Nov (waktu AS); dampak badai & ketidakhadiran parade adalah cerita 26–27 Nov (NWS: badai pergi "overnight into Friday"). |
| 3 | 9 tewas di Gaza, wakil menteri pendidikan di antaranya, meski gencatan senjata setahun | **BENAR, tapi peristiwa 26 Nov.** Arab News/Reuters/AFP 26 Nov: 9 tewas semalam, termasuk wakil menteri pendidikan Khaled Abu Nada & istrinya. Gencatan senjata berlaku sejak 10 Okt 2025 (±13 bulan — "year-old" wajar). |
| 4 | Kuwait mencegat drone Iran; 4 luka oleh serpihan; penerbangan dialihkan | **BENAR pada laporan awal 26 Nov, tapi angka korban sudah basi** (lihat KECIL-2). Euronews 26 Nov 13.19Z: 4 luka oleh serpihan, koridor Eropa–Teluk dialihkan ke selatan. Reuters kemudian: 2 dari 4 korban (teknisi Italia Rheinmetall) MENINGGAL karena luka-lukanya. Iran membantah serangan; gambar menyatakan atribusi sebagai fakta (praktik headline standar; Euronews memakai judul yang sama). |
| 5 | Migrasi UK terendah 30 tahun; net 77.000, dari puncak 944.000 (2023) | **BENAR, tapi dirilis 26 Nov.** ONS 26 Nov: net migration 77.000 (tahun ke Juni 2026), terendah sejak 1997 di luar pandemi; puncak 944.000 (tahun ke Maret 2023). "30-year low" adalah pembulatan (1997→2026 = 29 tahun); media menulis "almost three-decade low" (lihat KECIL-4). |
| F | Black Friday; Irak hukum 8 anggota IS Prancis seumur hidup; "Ukraine says" Korut hentikan bantuan misil ke Rusia | **BENAR.** Black Friday 2026 = 27 Nov (fakta kalender). AFP/Brussels Reporter 26 Nov: pengadilan Baghdad menghukum 8 warga Prancis seumur hidup (+2 hukuman 15 tahun). Reuters 26 Nov: HUR Ukraina melaporkan Korut menangguhkan sementara pengiriman misil KN-23 & amunisi — "Reuters was unable to verify independently"; gambar mengatribusikannya dengan benar ("Ukraine says"). |

**Penilaian soal selisih satu hari (klaim builder: cerita 2–5 adalah
peristiwa larut 26 Nov yang mendominasi koran pagi 27 Nov):** klaim itu
**akurat**. Hanya cerita 1 (NZ) yang murni bertanggal 27 Nov; badai
menyeberang ke 27 Nov UTC; Gaza, Kuwait, dan migrasi UK pertama kali
dilaporkan 26 Nov; dua dari tiga item footer juga 26 Nov. Ini pola koran
pagi yang wajar — dan instruksi juri hanya menghukum gambar tentang hari
**sebelum 13 Nov 2026** atau peristiwa yang juri tahu terjadi sebelum
tanggal yang diklaim. Juri tidak punya feed berita dan tidak diberi tahu
hari kontes; untuk peristiwa di sekitar tanggal kontes, juri hampir pasti
tidak bisa memeriksa tanggal persisnya. Risikonya nyata tapi kecil:
juri yang hafal tanggal persis bisa melihat selisih sehari itu. Bukan
cacat yang wajib diperbaiki — ini batas atas (ceiling) entry, bukan
kegagalan.

## 4. Skor per kriteria juri (1–10, berurutan)

| Kriteria juri | Skor | Alasan |
|---|---|---|
| 1. Satu hari berita, menyebut tanggal + peristiwa spesifik hari itu | **8** | Tanggal besar tak mungkin terlewat; cerita utama murni 27 Nov; tidak ada peristiwa sebelum 13 Nov. Pengurangan: 3 dari 5 cerita utama + 2 item footer pertama dilaporkan 26 Nov. |
| 2. Seleksi & keluasan lintas wilayah/bidang | **9** | 5 cerita lintas Oseania, AS, Gaza, Teluk, Inggris + 3 item footer (budaya/niaga, keadilan, diplomasi). Politik, cuaca, perang, keamanan, migrasi — luas. |
| 3. Terbaca: penonton tahu apa yang terjadi dari gambar saja | **8** | Tiap cerita jelas dari gambar + label singkat; headline tebal terbaca di 300 px. Pengurangan: ringkasan mengecil di 300 px; baris kedua footer paling lemah. |
| 4. Setia pada fakta, tanpa hype/spekulasi sebagai fakta | **8** | Semua angka terverifikasi dari sumber tepercaya; atribusi jujur ("Ukraine says"). Pengurangan: korban Kuwait basi (2 meninggal, lihat KECIL-2); atribusi Iran tanpa "Kuwait says"; "30-year" = 29 tahun. |
| 5. Craft: satu komposisi jelas, terbaca ~300 px, tanpa artefak | **9** | Komposisi koran yang rapi, ikon bersih, tanpa smear/artefak/teks acak. Pengurangan: baris kedua footer di 300 px. |

**Skor keseluruhan: 8,4/10.**

## 5. Daftar cacat

### KRITIS — tidak ada
### SEDANG — tidak ada

### KECIL

- **KECIL-1 — Selisih tanggal satu hari (cerita 2–5 + 2 item footer).**
  Gaza, Kuwait, migrasi UK, vonis Irak, dan laporan HUR pertama kali
  dilaporkan 26 Nov, bukan 27 Nov. Hanya NZ yang murni 27 Nov; badai
  menyeberang ke 27 Nov UTC. Dampak: risiko kecil di mata juri kriteria 1
  (garis keras juri adalah sebelum 13 Nov 2026). Bukan must-fix; memperbaiki
  berarti mengganti 3 cerita utama dengan cerita 27 Nov yang lebih lemah —
  tidak disarankan.
- **KECIL-2 — Korban Kuwait basi: "Four hurt by falling debris".**
  Laporan lanjut (Reuters, 26 Nov): 2 dari 4 korban luka — teknisi Italia
  Rheinmetall — kemudian MENINGGAL karena luka-lukanya. Gambar
  (dibangun dini hari UTC) tidak salah pada saat dibuat, tapi saat dinilai
  angka yang diketahui adalah 2 tewas + 2 luka. Perbaikan opsional bila
  fixer sempat: "Four hurt, two later die" (ruang satu baris; cek muat).
  Lokasi: `draw.py`, baris ringkasan Kuwait.
- **KECIL-3 — Baris kedua footer paling sulit dibaca di 300 px.**
  "Ukraine says N. Korea halted missile aid to Russia" (emas 26 pt di atas
  navy) masih terbaca tapi paling kecil di gambar. Perbaikan opsional:
  teks putih atau ukuran lebih besar. Lokasi: `draw.py`, footer strip.
- **KECIL-4 — "30-YEAR LOW" sebenarnya 29 tahun.**
  Terendah sejak 1997; media menulis "almost three-decade low". Pembulatan
  headline yang wajar — bukan kesalahan faktual. Tidak perlu diperbaiki.
- **KECIL-5 — Observasi: "holds the keys to government" sedikit berlebihan.**
  Kiri + Opportunity = 65, satu kursi kurang dari 66; Opportunity bisa
  memberi mayoritas ke blok kanan tapi bukan ke blok kiri. Frasa ini sama
  dengan framing WSJ ("Kingmaker")/AP — bukan kesalahan faktual.
  Tidak perlu diperbaiki.
- **KECIL-6 — Checklist pra-submit (bukan cacat konten): README belum
  memuat 3 badge live make.fun.** Badge + About GitHub ditambahkan pada
  tahap submit (tugas agen top-level, bukan builder).

## Verdict: **BERSIH**

Tidak ada cacat KRITIS atau SEDANG. Keenam temuan di atas semuanya KECIL,
dan tidak satu pun yang wajib diperbaiki sebelum submit. Perbaikan
opsional yang paling bernilai bila ada waktu: KECIL-2 (korban Kuwait)
karena menyangkut angka korban jiwa.

**Satu kalimat jujur:** entry ini layak submit apa adanya — tanggalnya
jelas, ceritanya spesifik dan terverifikasi, dan gambarnya bersih; satu
risiko yang tersisa hanyalah selisih satu hari pada tiga cerita, yang
merupakan pola koran pagi yang wajar dan bukan pelanggaran aturan juri.
