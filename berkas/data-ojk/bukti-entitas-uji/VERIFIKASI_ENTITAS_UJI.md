# Verifikasi Data Mentah Entitas Uji dan Data OJK

Usulan TA 2361021, Vincentius Bryan Kwandou. Diperiksa 6 Desember 2026.

Folder ini berisi dokumen mentah resmi OJK yang menjadi dasar status izin setiap entitas uji. Setiap angka di bawah dapat dicek langsung ke berkas di folder ini. Daftar sidik SHA-256 semua berkas ada di `MANIFEST_SHA256.csv`.

## 1. Isi folder

| Folder atau berkas | Isi |
|---|---|
| `01_direktori_lpbbti_2026/` | 10 edisi Direktori LPBBTI berizin dari OJK, Januari sampai Agustus 2026 (PDF dan teksnya), `rekap_jumlah_penyelenggara_2026.csv`, `daftar_nama_pt_per_edisi.csv` |
| `02_pengumuman_pencabutan_izin_ojk/` | 9 pengumuman dan siaran pers OJK (PDF dan teksnya) tentang pencabutan, pengembalian izin, dan ganti nama; teks halaman Direktori 2 Maret 2022 (UangTeman); halaman HTML aslinya di `html_asli/` |
| `03_statistik_portal_data/` | `Mapping Statistik LPBBTI.xlsx` dari OJK dan pengumuman peralihan statistik LPBBTI ke Portal Data |
| `04_tangkapan_direktori_lama/` | Gambar halaman Direktori per 10 Januari 2021 dan per 2 Maret 2022 sebagai bukti visual nomor izin awal |
| `verifikasi_entitas_uji.csv` | Tabel 22 entitas: izin awal, status 2026, KEP pencabutan, jenis, alasan OJK, berkas bukti, lama berizin |
| `fakta_verifikasi_resmi_6des2026.json` | Isi tabel yang sama dalam JSON |
| `MANIFEST_SHA256.csv` | Nama, ukuran, dan SHA-256 setiap berkas |

## 2. Jumlah penyelenggara berizin 2026

| Edisi | Jumlah |
|---|---|
| 31 Januari 2026 | 95 |
| 13 Februari 2026 | 95 |
| 28 Februari 2026 | 95 |
| 2 Maret 2026 | 95 |
| Maret 2026 | 95 |
| 2 April 2026 | 94 |
| Mei 2026 | 94 |
| Juni 2026 | 94 |
| Juli 2026 | 94 |
| Agustus 2026 | 94 |

Penurunan dari 95 menjadi 94 terjadi karena PT Astra Welab Digital Arta (Maucash) dicabut izinnya dengan KEP-11/D.06/2026 tanggal 2 April 2026.

Dua catatan pembacaan:

1. Teks tabel edisi 31 Januari, 28 Februari, dan "Maret 2026" identik, walaupun ketiga berkas PDF-nya berbeda byte. OJK memuat ulang tabel yang sama dengan nama berkas berbeda.
2. Nama PT Layanan Keuangan Berbagi (DanaRupiah) di edisi tersebut muncul sebagai PT Pindar Berbagi Bersama di edisi 13 Februari, 2 Maret, dan edisi sesudahnya, dengan nomor izin yang sama, KEP-18/D.05/2020 tanggal 19 Mei 2020. Nomor izin yang sama menunjukkan perubahan nama, bukan penyelenggara baru. Pengumuman OJK tentang perubahan nama ini tidak termasuk dalam folder ini.

Sampel acak 10 entitas berizin diambil dari edisi Maret 2026 (95 penyelenggara). Kesepuluhnya masih tercantum di edisi Agustus 2026.

Kolom teks hasil ekstraksi PDF Direktori kadang bergeser antarbaris (nama aplikasi, situs web, atau nomor KEP tertukar baris). Karena itu, jumlah penyelenggara dihitung dari nomor urut baris, dan nomor izin dicocokkan secara visual dengan gambar halaman.

## 3. Entitas uji

### 3.1 Sepuluh entitas berizin (sampel acak, benih 2361021)

| Merek | Perusahaan | Izin usaha | Tanggal izin | Status Agustus 2026 |
|---|---|---|---|---|
| Danamas | PT Pasar Dana Pinjaman | KEP-49/D.05/2017 | 6 Juli 2017 | berizin |
| Crowdo | PT Mediator Komunitas Indonesia | KEP-133/D.05/2019 | 13 Desember 2019 | berizin |
| JULO | PT JULO Teknologi Finansial | KEP-16/D.05/2020 | 19 Mei 2020 | berizin |
| OVO Finansial | PT Indonusa Bara Sejahtera | KEP-19/D.05/2020 | 19 Mei 2020 | berizin |
| Easycash | PT Indonesia Fintopia Technology | KEP-49/D.05/2020 | 16 Oktober 2020 | berizin |
| Cashcepat | PT Artha Permata Makmur | KEP-12/D.05/2021 | 23 Februari 2021 | berizin |
| cicil | PT Cicil Solusi Mitra Teknologi | KEP-20/D.05/2021 | 14 April 2021 | berizin |
| Duha Syariah | PT Duha Madani Syariah | KEP-32/D.05/2021 | 21 April 2021 | berizin |
| Restock.ID | PT Cerita Teknologi Indonesia | KEP-52/D.05/2021 | 2 Juni 2021 | berizin |
| KlikCair | PT Klikcair Magga Jaya | KEP-103/D.05/2021 | 17 September 2021 | berizin |

Nomor dan tanggal izin dicocokkan secara visual dengan gambar Direktori per 2 Maret 2022 di folder `04_tangkapan_direktori_lama/`.

### 3.2 Delapan entitas dicabut

| Merek | Izin awal | KEP pencabutan | Tanggal | Jenis menurut OJK | Lama berizin |
|---|---|---|---|---|---|
| TaniFund | KEP-64/D.05/2021, 2 Agustus 2021 | KEP-19/D.06/2024 | 3 Mei 2024 | dicabut sebagai sanksi | 2,8 tahun |
| Investree | KEP-45/D.05/2019, 13 Mei 2019 | KEP-53/D.06/2024 | 21 Oktober 2024 | dicabut sebagai sanksi | 5,4 tahun |
| Jembatan Emas | KEP-87/D.05/2021, 31 Agustus 2021 | KEP-33/D.06/2024 | 3 Juli 2024 | izin dikembalikan | 2,8 tahun |
| Danafix | KEP-93/D.05/2021, 8 September 2021 | KEP-6/D.06/2023 | 29 Agustus 2023 | izin dikembalikan | 2,0 tahun |
| Ringan | KEP-65/D.05/2021, 2 Agustus 2021 | KEP-17/D.06/2025 | 24 April 2025 | izin dikembalikan | 3,7 tahun |
| Crowde | KEP-102/D.05/2021, 17 September 2021 | KEP-68/D.06/2025 | 6 November 2025 | dicabut sebagai sanksi | 4,1 tahun |
| Maucash | KEP-84/D.05/2019, 30 September 2019 | KEP-11/D.06/2026 | 2 April 2026 | izin dikembalikan | 6,5 tahun |
| UangTeman | KEP-50/D.05/2019, 24 Mei 2019 | tidak tercantum di sumber OJK | paling lambat 2 Maret 2022 | OJK tidak menyebut jenisnya | 2,8 tahun |

Lama berizin dihitung dari tanggal izin usaha, bukan tanggal terdaftar, sampai tanggal KEP pencabutan.

### 3.3 Calon yang dikeluarkan dan alasannya

| Merek | Alasan dikeluarkan | Bukti |
|---|---|---|
| Dhanapala (PT Semangat Gotong Royong) | Izin dikembalikan karena langkah strategis pemegang saham (keputusan grup usaha), KEP-35/D.06/2024 tanggal 5 Juli 2024 | PENG-25/PL.02/2024 |
| Mekar | Tidak dicabut. Masih berizin per Agustus 2026 | Direktori Agustus 2026 |
| KrediFazz | Tidak dicabut. Hanya ganti nama dari PT FinAccel Digital Indonesia (PENG-15/PL.02/2024, 26 April 2024). Masih berizin per Agustus 2026 | PENG-15/PL.02/2024 dan Direktori Agustus 2026 |
| Indosaku | Tidak dicabut. Masih berizin per Agustus 2026 | Direktori Agustus 2026 |

## 4. Perubahan dibanding catatan 1 Desember 2026

1. Nomor izin awal TaniFund, Investree, Jembatan Emas, Danafix, dan Crowde sebelumnya tertulis "tidak ditemukan" atau "tidak terverifikasi". Sekarang nomor itu diisi dari Direktori resmi OJK.
2. Izin awal UangTeman (KEP-50/D.05/2019) dan Ringan (KEP-65/D.05/2021) sebelumnya belum diverifikasi. Sekarang keduanya terverifikasi.
3. KEP pencabutan Danafix sebelumnya hanya bersumber dari Kontan. Sekarang bersumber dari pengumuman OJK PENG-20/PL.02/2023.
4. Tanggal pencabutan Maucash dipastikan 2 April 2026 (KEP-11/D.06/2026). Tanggal "8 Februari 2026" dari satu sumber media tidak dipakai.
5. Status Mekar, KrediFazz, dan Indosaku sebelumnya "belum dikonfirmasi karena PDF Direktori tidak terbaca". Sekarang PDF Direktori Agustus 2026 terbaca, dan ketiganya masih berizin. Ketiganya sejak awal sudah ditandai tidak memenuhi syarat, jadi daftar entitas uji tidak berubah.

Berkas lama di `01_entitas_uji` (misalnya `dicabut_kandidat.json` dan `fakta_gabungan.json`) tidak diubah. Folder ini melengkapinya dengan bukti resmi.

## 5. Data yang tidak tersedia dari OJK

1. Nomor KEP pencabutan UangTeman tidak tercantum di halaman OJK yang dibuka. OJK hanya menulis bahwa sampai 2 Maret 2022 terdapat satu pencabutan izin usaha, yaitu PT Digital Alpha Indonesia (Uang Teman).
2. Sejak periode Januari 2026, statistik LPBBTI tidak lagi diterbitkan sebagai Excel. OJK memindahkannya ke Portal Data (https://data.ojk.go.id/SJKPublic). Karena itu, statistik tahunan terakhir dalam bentuk Excel adalah Desember 2025.
