# Bukti jumlah PDF aturan: 224 dokumen PDF

Naskah subbab 3.3.3 (revisi 6 Desember 2026) menyebut arsip aturan memuat **224 dokumen PDF dalam 14 kelompok aturan**. Seluruhnya ada di repo ini.

| Ukuran | Jumlah |
|---|---|
| Aturan (folder aturan) | 119 |
| Berkas PDF | 234 |
| Dokumen PDF unik (isi berbeda, dihitung dari SHA-256) | **224** |
| Berkas yang merupakan salinan ganda dokumen yang sama | 10 |
| Berkas docx rancangan OJK (tidak dihitung sebagai PDF) | 21 |

Dicek pada 6 Desember 2026:

1. Setiap berkas diawali tanda `%PDF-`, artinya PDF asli, bukan halaman error yang diberi nama .pdf.
2. Sidik SHA-256 ke-234 berkas PDF di repo ini identik dengan ke-234 berkas di arsip asli (`06_arsip_aturan_fintech_1847-2026` di laptop).
3. Daftar per berkas (nama, ukuran, SHA-256, dan tanda salinan ganda): [`daftar_pdf_repo_ini.csv`](daftar_pdf_repo_ini.csv) dan [`daftar_pdf_arsip_lengkap.csv`](daftar_pdf_arsip_lengkap.csv).

## Letak di repo

| Folder | Aturan | PDF |
|---|---|---|
| [`aturan-ojk-2015-2026/`](aturan-ojk-2015-2026/) | 61 | 128 (+21 docx) |
| [`aturan-bi-uu-dan-ojk-sebelum-2015/`](aturan-bi-uu-dan-ojk-sebelum-2015/) | 58 | 106 |
| **Jumlah** | **119** | **234 berkas, 224 dokumen unik** |

## Rincian 14 kelompok

| Kelompok | Berkas PDF | Dokumen unik |
|---|---|---|
| Pembayaran BI | 71 | 69 |
| P2P lending (LPBBTI) | 38 | 38 |
| ITSK | 30 | 30 |
| Undang-undang | 24 | 23 |
| OJK lintas sektor | 17 | 17 |
| Aset kripto (di luar LPBBTI) | 14 | 13 |
| Urun dana | 9 | 9 |
| Bank digital | 7 | 7 |
| PP dan Permen | 6 | 6 |
| Laku Pandai | 5 | 5 |
| Manajemen risiko TI | 4 | 3 |
| Fatwa syariah | 2 | 2 |
| BNPL paylater | 1 | 1 |
| Hukum perdata (KUH Perdata 1847) | 1 | 1 |
| `_ringkasan_dan_FAQ` (salinan utama untuk akses cepat) | 5 | 0 (kelimanya sama dengan berkas di folder aturannya) |
| **Jumlah** | **234** | **224** |

## Sepuluh salinan ganda

Berkas berikut isinya sama persis dengan berkas lain, sehingga tidak dihitung dua kali dalam angka 224:

1. 5 berkas di `_ringkasan_dan_FAQ`: salinan POJK 77/2016, ringkasan dan siaran pers POJK 10/2022, FAQ POJK 40/2024, dan FAQ SEOJK 19/2025.
2. PBI 20/6/PBI/2018 dan PBI 22/23/PBI/2020: masing-masing diunduh dua kali dengan nama berbeda dari situs BI.
3. UU 7/1992 (Perbankan): dua nama berkas, isi sama.
4. POJK 23/2025: dua nama berkas, isi sama.
5. SEOJK 22/SEOJK.05/2021: tersimpan di folder SEOJK itu dan di folder POJK 4/POJK.05/2021 yang dilaksanakannya.

## Tambahan 6 Desember 2026

Naskah resmi yang sebelumnya belum tersimpan sudah diunduh dari situs resmi: SEOJK 19/SEOJK.06/2025, SP 76/OJK/GKPB/V/2025, SP 185 RDKB September 2026 (memuat rancangan perubahan POJK 40/2024), POJK 29/2024, POJK 22/2023, POJK 11/POJK.03/2022, dan Permenkominfo 5/2020 (naskah dan abstrak dari JDIH Komdigi), serta KUH Perdata dari Wikimedia Commons karena tidak ada PDF resmi pemerintah. Kini setiap folder aturan berisi sekurang-kurangnya satu PDF atau docx.

## Cara cek sendiri

Di folder repo hasil clone:

```
find data-ojk/aturan-ojk-2015-2026 data-ojk/aturan-bi-uu-dan-ojk-sebelum-2015 -iname "*.pdf" | wc -l                                  # 234 berkas
find data-ojk/aturan-ojk-2015-2026 data-ojk/aturan-bi-uu-dan-ojk-sebelum-2015 -iname "*.pdf" -exec sha256sum {} + | cut -c1-64 | sort -u | wc -l   # 224 dokumen unik
```
