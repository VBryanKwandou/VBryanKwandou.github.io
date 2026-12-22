# Ketersediaan Data: Aturan, Penyelenggara Berizin, dan Penyelenggara yang Keluar

Usulan TA 2361021, Vincentius Bryan Kwandou. Disusun 6 Desember 2026.

Dokumen ini menjawab pertanyaan apakah data aturan, 100 entitas aktif, 30 entitas yang izinnya dicabut, serta data mentah 90 entitas sukses dan 30 entitas gagal dapat diperoleh. Semua angka dihitung dari 65 edisi Direktori resmi OJK, mulai 25 Januari 2018 sampai Agustus 2026. Seluruh PDF-nya ada di folder ini.

## 1. Jawaban singkat

| Yang ditanyakan | Bisa diperoleh? | Fakta dari data OJK |
|---|---|---|
| Data aturan | Ya, sudah ada | 224 dokumen PDF unik (234 berkas) dalam 14 kelompok, di folder `aturan-ojk-2015-2026/` dan `aturan-bi-uu-dan-ojk-sebelum-2015/` |
| 100 entitas aktif | Tidak, jumlahnya tidak ada | Direktori Agustus 2026 hanya memuat **94** penyelenggara berizin (95 pada Januari–Maret 2026). Jumlah penyelenggara berizin tertinggi sepanjang sejarah adalah **103** (3 Januari 2022). Tidak ada izin usaha baru sesudah 23 Desember 2021. Seluruh 94 penyelenggara disediakan. |
| 30 entitas yang izin usahanya dicabut | Tidak, jumlahnya tidak ada | Sepanjang 2018–2026, hanya **9** penyelenggara berizin yang kehilangan izin usaha: 3 dicabut sebagai sanksi, 5 dikembalikan oleh perusahaan, dan 1 (UangTeman) tanpa keterangan jenis dari OJK. Seluruhnya disediakan beserta pengumuman OJK. |
| 90 entitas sukses | Ya | Dari 94 yang berizin, semuanya sudah berizin sekurang-kurangnya 4,7 tahun per Agustus 2026 |
| 30 entitas gagal | Ya, dengan definisi diperluas | Selain 9 yang kehilangan izin usaha, ada **67** penyelenggara yang pernah terdaftar resmi di OJK (2017–2021), tetapi tanda terdaftarnya berakhir sebelum mendapat izin usaha. Total yang keluar ada **76**. |
| Data mentah per entitas | Ya, dengan batas sumber | Dataset 90 sukses + 30 gagal (folder `04_dataset_90_sukses_30_gagal/`) memuat profil usaha 120 entitas dengan 14 isian formulir sistem. Terisi **1.002 dari 1.680 isian (60%)**, rata-rata 8,6 isian untuk kelompok sukses dan 7,6 untuk kelompok gagal. Setiap isian punya kutipan persis dan URL arsip; **945 kutipan dicek otomatis ada persis di berkas sumber**, sedangkan kutipan yang tidak cocok dibuang. Sepuluh entitas tidak punya sumber yang layak (situs tanpa arsip, kosong, atau domainnya sudah dipakai pihak lain). Untuk semua 170 penyelenggara juga tersedia identitas, nomor KEP atau tanda terdaftar, jejak per edisi, status, dan arsip situs Wayback (161 situs; 100 berisi teks terbaca minimal 500 karakter). |

## 2. Rincian 170 penyelenggara yang pernah tercatat

| Kelompok | Jumlah | Lembar Excel |
|---|---|---|
| Masih berizin per Direktori Agustus 2026 | 94 | `Berizin_94` |
| Keluar setelah memperoleh izin usaha | 9 | `Keluar_izin_usaha_9` |
| Keluar ketika masih berstatus terdaftar | 67 | `Keluar_terdaftar_67` |
| **Jumlah** | **170** | `Semua_170` |

Sembilan penyelenggara yang kehilangan izin usaha:

| Aplikasi | Perusahaan | Izin usaha | KEP pencabutan | Tanggal | Jenis menurut OJK |
|---|---|---|---|---|---|
| UangTeman | PT Digital Alpha Indonesia | KEP-50/D.05/2019 | tidak tercantum | antara 3 Januari dan 2 Maret 2022 | tidak disebut |
| Danafix | PT Danafix Online Indonesia | KEP-93/D.05/2021 | KEP-6/D.06/2023 | 29 Agustus 2023 | dikembalikan |
| TaniFund | PT Tani Fund Madani Indonesia | KEP-64/D.05/2021 | KEP-19/D.06/2024 | 3 Mei 2024 | sanksi |
| Jembatan Emas | PT Akur Dana Abadi | KEP-87/D.05/2021 | KEP-33/D.06/2024 | 3 Juli 2024 | dikembalikan |
| Dhanapala | PT Semangat Gotong Royong | KEP-23/D.05/2021 | KEP-35/D.06/2024 | 5 Juli 2024 | dikembalikan (keputusan grup usaha) |
| Investree | PT Investree Radhika Jaya | KEP-45/D.05/2019 | KEP-53/D.06/2024 | 21 Oktober 2024 | sanksi |
| Ringan | PT Ringan Teknologi Indonesia | KEP-65/D.05/2021 | KEP-17/D.06/2025 | 24 April 2025 | dikembalikan |
| Crowde | PT Crowde Membangun Bangsa | KEP-102/D.05/2021 | KEP-68/D.06/2025 | 6 November 2025 | sanksi |
| Maucash | PT Astra Welab Digital Arta | KEP-84/D.05/2019 | KEP-11/D.06/2026 | 2 April 2026 | dikembalikan |

Tanggal setiap pencabutan sesuai dengan Direktori: perusahaan itu masih tercantum di edisi sebelum tanggal pencabutan dan tidak tercantum lagi di edisi sesudahnya (lihat kolom `terakhir_tercatat` dan `tidak_ada_lagi_per`).

## 3. Mengapa angka ini dapat dipercaya

1. Ke-58 PDF Direktori 2018–2025 diunduh langsung dari ojk.go.id. Alamat aslinya tercatat di `01_direktori_ojk_2018-2025/_log_unduhan.json`. Edisi 2021–2025 yang sudah ada di folder entitas uji dan edisi 2026 di folder `bukti-entitas-uji/` ikut dibaca.
2. Tabel PDF dibaca per sel dengan PyMuPDF, sehingga nama PT, nomor KEP, dan tanggal tidak tertukar baris seperti pada ekstraksi teks biasa.
3. Hasil hitungan cocok dengan angka yang ditulis OJK sendiri. Judul berkas "161 Penyelenggara LPMUBTI per 30 April 2020" menyebut 161, dan hasil hitungan juga 161. Edisi 2026 memberi 95 lalu 94, sama dengan verifikasi sebelumnya.
4. Perusahaan yang berganti nama tidak dihitung sebagai keluar. Dua nama dianggap satu perusahaan bila nomor KEP atau nomor tanda terdaftarnya sama dan keduanya tidak muncul bersamaan dalam satu edisi. Contohnya: PT FinAccel Digital Indonesia menjadi PT KrediFazz Digital Indonesia (KEP-81/D.05/2021), PT Sens Teknologi Indonesia menjadi PT Indosaku Digital Teknologi (KEP-86/D.05/2021), PT Mekar Investama Sampoerna menjadi PT Mekar Investama Teknologi (KEP-127/D.05/2019), PT Layanan Keuangan Berbagi menjadi PT Pindar Berbagi Bersama (KEP-18/D.05/2020), PT iGrow Resources Indonesia menjadi PT LinkAja Modalin Nusantara (KEP-75/D.05/2021), dan PT Lufax Technology Indonesia (aplikasi Puhui Lending) menjadi PT Ringan Teknologi Indonesia (S-729/NB.213/2019).
5. Nomor izin awal sembilan penyelenggara yang keluar sama dengan hasil cek visual gambar halaman Direktori yang sudah dilakukan sebelumnya (`bukti-entitas-uji/04_tangkapan_direktori_lama/`).

## 4. Batasan

1. Direktori tidak memuat alasan keluarnya 67 penyelenggara berstatus terdaftar. Alasan per perusahaan, misalnya pembatalan tanda terdaftar atau permohonan izin yang tidak dilanjutkan, tidak diisi tanpa sumber.
2. Edisi Desember 2018 berupa gambar tanpa teks sehingga tidak terbaca. Edisi Januari, Agustus, Oktober, dan 9 Desember 2018 serta Februari dan April 2019 hanya terbaca namanya, tanpa nomor tanda terdaftar. Edisi lain sebelum dan sesudahnya menutup celah ini.
3. Nama aplikasi dan situs diambil dari edisi terakhir yang memuatnya. Arsip situs Wayback adalah tangkapan halaman depan pada tanggal terdekat dengan masa perusahaan masih tercatat.
4. Profil usaha 120 entitas disusun dari situs penyelenggara sendiri (arsip Wayback), bukan dari laporan keuangan. Isian `biaya` (struktur biaya perusahaan) hanya terisi 12 dari 120 karena situs jarang memuatnya. Isian modal disetor diisi dengan syarat minimum Pasal 4 POJK 77/POJK.01/2016, bukan angka modal aktual. Profil 18 entitas uji naskah memakai hasil riset 1–5 Desember 2026.
5. Seleksi dataset memakai aturan tetap: 90 sukses = 10 entitas uji + 80 acak (benih 2361021) dari 84 penyelenggara berizin lain; 30 gagal = 8 entitas uji yang izinnya dicabut atau dikembalikan + 22 acak (benih 2361021) dari 67 yang keluar saat terdaftar. Dhanapala tidak dimasukkan karena berhenti atas keputusan grup usaha, sesuai aturan naskah.

## 5. Isi folder

| Berkas atau folder | Isi |
|---|---|
| `DAFTAR_INDUK_LPBBTI_2018-2026.xlsx` | Lembar Ringkasan, Berizin_94, Keluar_izin_usaha_9, Keluar_terdaftar_67, Semua_170, Jumlah_per_edisi |
| `berizin_94.csv`, `keluar_izin_usaha_9.csv`, `keluar_terdaftar_67.csv`, `semua_170.csv`, `jumlah_per_edisi.csv` | Isi yang sama dalam CSV |
| `01_direktori_ojk_2018-2025/` | 58 PDF Direktori OJK beserta log unduhan (URL asli dan SHA-256), ditambah Direktori 31 Desember 2025 |
| `02_arsip_situs_wayback/` | HTML dan teks halaman depan situs setiap penyelenggara dari Wayback Machine, beserta log |
| `04_dataset_90_sukses_30_gagal/` | `PROFIL_USAHA_120_ENTITAS.xlsx` (lembar Profil_120, Bukti_kutipan, Belum_terisi), `isian_profil_120.json/.csv`, `dataset_90_sukses_30_gagal.xlsx/.csv`, 120 berkas data mentah per entitas, `sumber_halaman/` (halaman arsip yang dikutip), dan `audit_kutipan_ditolak.csv` |
| `03_skrip/` | Skrip pengunduh, pembaca tabel, rekap, dan pengambil arsip situs, untuk mengulang hitungan |
| `MANIFEST_SHA256.csv` | Ukuran dan SHA-256 setiap berkas |

## 6. Cara mengulang hitungan

```
python 03_skrip/induk2.py <folder_pdf_2018-2025> <folder_direktori_2026> edisi.json
python 03_skrip/rekap2.py edisi.json induk.csv
```

Skrip memerlukan PyMuPDF (`pip install pymupdf`).
