# Data OJK

Data resmi Otoritas Jasa Keuangan (OJK) yang dipakai pada Usulan TA 2361021 (subbab 3.3.3 dan 3.4 butir b naskah revisi 6 Desember 2026).

## Isi folder

| Berkas / folder | Isi | Sumber |
|---|---|---|
| [`aturan-ojk-2015-2026/`](aturan-ojk-2015-2026/) | 61 aturan/dokumen OJK 2015–2026: 128 PDF dan 21 docx rancangan (POJK, SEOJK, PADK, siaran pers, abstrak, FAQ). Daftar per berkas ada di README folder itu. | ojk.go.id, JDIH OJK |
| [`aturan-bi-uu-dan-ojk-sebelum-2015/`](aturan-bi-uu-dan-ojk-sebelum-2015/) | 58 aturan, 106 PDF: Bank Indonesia, undang-undang, PP/Permen, fatwa DSN-MUI, KUH Perdata, dan OJK sebelum 2015. Bersama folder di atas: 119 aturan, 234 berkas PDF, **224 dokumen PDF unik** sesuai naskah. | situs BI, JDIH BPK, peraturan.go.id, OJK |
| `Statistik_LPBBTI_Desember_2021.xlsx` | Statistik LPBBTI Januari–Desember 2021 (22 lembar) | [Statistik Fintech OJK](https://www.ojk.go.id/id/kanal/iknb/data-dan-statistik/fintech/Default.aspx) |
| `Statistik_LPBBTI_Desember_2022.xlsx` | Statistik LPBBTI Januari–Desember 2022 (22 lembar) | idem |
| `Statistik_LPBBTI_Desember_2023.xlsx` | Statistik LPBBTI Desember 2022–Desember 2023 (24 lembar) | idem |
| `Statistik_LPBBTI_Desember_2024.xlsx` | Statistik LPBBTI Desember 2023–Desember 2024 (24 lembar) | idem |
| `Statistik_LPBBTI_Desember_2025.xlsx` | Statistik LPBBTI Desember 2024–Desember 2025 (24 lembar) | idem |
| `Direktori_LPBBTI_31_Maret_2026.pdf` | Daftar 95 penyelenggara LPBBTI berizin per 31 Maret 2026: nama PT, nama aplikasi, nomor KEP izin, tanggal izin, jenis usaha (konvensional/syariah), situs web | [Direktori LPBBTI 31 Maret 2026](https://ojk.go.id/id/kanal/iknb/data-dan-statistik/direktori/fintech/Pages/Direktori-LPBBTI-31-Maret-2026.aspx) |
| `ringkasan_nasional_2021-2025.json` | Jumlah penyaluran nasional per tahun, hasil hitung dari Tabel 6 | dihitung dari xlsx di atas |
| [`BUKTI_JUMLAH_PDF.md`](BUKTI_JUMLAH_PDF.md) | Bukti 224 dokumen PDF aturan (234 berkas, 10 salinan ganda) ada di repo ini, beserta daftar SHA-256 setiap berkas (`daftar_pdf_repo_ini.csv`, `daftar_pdf_arsip_lengkap.csv`) | dihitung dari berkas |
| [`bukti-entitas-uji/`](bukti-entitas-uji/) | Dokumen mentah status izin entitas uji: 10 edisi Direktori LPBBTI Januari–Agustus 2026 (95 lalu 94 penyelenggara), 9 pengumuman/siaran pers OJK tentang pencabutan dan pengembalian izin, Mapping Statistik LPBBTI (xlsx), gambar Direktori 2021–2022 untuk nomor izin awal, tabel verifikasi 22 entitas (CSV, JSON, DOCX, PDF), dan manifes SHA-256. Penjelasan: [`VERIFIKASI_ENTITAS_UJI.md`](bukti-entitas-uji/VERIFIKASI_ENTITAS_UJI.md) | ojk.go.id |
| [`BUKTI_PROYEKTOR_DATA_OJK.pdf`](BUKTI_PROYEKTOR_DATA_OJK.pdf) | 14 slide bukti untuk ditayangkan: potongan asli PDF OJK dengan baris yang ditandai (94 berizin per 14 Agustus 2026; 103 per 3 Januari 2022; 164 per 20 Desember 2019; kop dan nomor KEP tiap pengumuman pencabutan) | ojk.go.id |
| [`daftar-induk-lpbbti/`](daftar-induk-lpbbti/) | Daftar induk 170 penyelenggara yang pernah tercatat di 65 edisi Direktori OJK (25 Januari 2018 sampai Agustus 2026): 94 masih berizin, 9 kehilangan izin usaha (3 dicabut sebagai sanksi, 5 dikembalikan, 1 tanpa keterangan jenis), dan 67 keluar ketika masih berstatus terdaftar. Isinya Excel/CSV, 59 PDF Direktori 2018–2025 dari ojk.go.id, arsip situs tiap penyelenggara dari Wayback Machine, dataset 90 sukses + 30 gagal dengan profil usaha 120 entitas (`04_dataset_90_sukses_30_gagal/PROFIL_USAHA_120_ENTITAS.xlsx`: 1.002 isian, 945 kutipan teraudit), skrip, dan manifes SHA-256. Penjelasan: [`JAWABAN_KETERSEDIAAN_DATA.pdf`](daftar-induk-lpbbti/JAWABAN_KETERSEDIAAN_DATA.pdf) | ojk.go.id, web.archive.org |
| `_cek_angka.py` | Skrip untuk menghitung ulang angka di bawah langsung dari xlsx (`python _cek_angka.py`) | — |

## Angka utama (hasil `_cek_angka.py`)

| Tahun | Penyaluran Jan–Des (miliar Rp), Tabel 6 baris JUMLAH | Outstanding Desember (miliar Rp), Tabel 9 | TWP90 Desember, Tabel 9 |
|---|---|---|---|
| 2021 | 155.970,7 | 29.880,3 | 2,29% |
| 2022 | 225.549,5 | 51.122,8 | 2,78% |
| 2023 | 241.561,4 | 59.644,5 | 2,93% |
| 2024 | 300.655,8 | 77.024,2 | 2,60% |
| 2025 | 340.821,7 | 96.617,4 | 4,32% |

Catatan cara hitung:

1. Tabel 6 = Penyaluran Pinjaman kepada Penerima Pinjaman berdasarkan Lokasi. Tabel 9 = Outstanding Pinjaman dan TWP90 berdasarkan Lokasi (per provinsi).
2. Berkas 2023–2025 memuat 13 kolom bulan (Desember tahun sebelumnya ditambah Januari–Desember), jadi penyaluran tahunan dijumlahkan dari 12 kolom terakhir.
3. TWP90 adalah tingkat wanprestasi di atas 90 hari. Batas pendanaan macet dalam POJK 40/2024 Pasal 172 adalah 5%.

## Peran dalam penelitian

1. Indikator D1a (pertumbuhan pasar) memakai penyaluran 2021 dan 2025: Rp155.970,7 miliar menjadi Rp340.821,7 miliar.
2. Indikator risiko kredit memakai TWP90 per provinsi dari Tabel 9.
3. Berkas 2022–2024 melengkapi deret 2021–2025 sehingga tren tiap tahun dapat dicek.
4. Direktori LPBBTI menjadi patokan status izin entitas uji (berizin atau dicabut).
5. Aturan OJK menjadi dasar rubrik 10 indikator, terutama POJK 40/2024 Pasal 7, 52, 130, 148, 150, 161, 164, 172, 196, dan 200.

Semua berkas adalah publikasi resmi OJK dan disimpan untuk keperluan studi.
