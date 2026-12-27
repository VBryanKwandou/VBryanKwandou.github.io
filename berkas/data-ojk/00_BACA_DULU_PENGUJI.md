# Baca dulu: peta data penelitian LPBBTI (untuk penguji)

Disusun otomatis pada 2026-12-27 21:24 dari isi folder ini. Semua angka di bawah dihitung skrip `14_skrip/alat/tulis_baca_dulu.py`, bukan diketik tangan.

## Dua versi data

| Folder | Isi | Untuk |
|---|---|---|
| `data-mentah-lengkap-tanpa-sensor/` | semua data mentah tanpa sensor: nama perusahaan asli, kutipan asli, berkas sumber txt, bukti PDF, dokumen resmi, log, skrip, dan kunci uji buta | bukti keaslian (bila data dituduh tidak valid atau dibuat-buat) |
| `uji-buta-tersensor/` | ringkasan profil dengan nama perusahaan, merek, situs, nama orang, dan status izin disamarkan; tanpa kunci label | yang dipakai penelitian dan penilai uji buta |

Setiap folder punya `MANIFEST_SHA256.csv`: daftar semua berkas beserta ukuran dan sidik SHA-256. Berkas yang diubah satu byte saja akan berbeda sidiknya.

## Jawaban atas data yang diminta di kertas usulan

| Permintaan | Yang tersedia | Letak |
|---|---|---|
| Data aturan | 234 berkas PDF aturan (lihat `BUKTI_JUMLAH_PDF.md`: 224 dokumen unik). POJK 40/2024 dipecah per pasal: 237 pasal | `aturan-ojk-2015-2026/`, `aturan-bi-uu-dan-ojk-sebelum-2015/`, `data-mentah-lengkap-tanpa-sensor/15_aturan/` |
| 100 entitas aktif | Direktori OJK Agustus 2026 hanya memuat 94 penyelenggara berizin (tertinggi sepanjang sejarah 103, pada 3 Januari 2022). Semua 94 disediakan: 90 di sampel sukses + 4 tambahan | `daftar-induk-lpbbti/JAWABAN_KETERSEDIAAN_DATA.md` |
| 30 entitas izin dicabut | Sepanjang 2018-2026 hanya 9 penyelenggara berizin yang kehilangan izin usaha. Ditambah 67 yang tanda terdaftarnya berakhir, total yang keluar 76: 30 di sampel gagal + 46 tambahan | sama |
| Data mentah 90 sukses dan 30 gagal | 90 sukses + 30 gagal, masing-masing dengan berkas sumber txt + PDF | `data-mentah-lengkap-tanpa-sensor/01_...` s.d. `05_...` |
| Populasi lengkap | 170 entitas = semua penyelenggara yang pernah tercantum di 65 edisi Direktori OJK (25 Jan 2018 s.d. Agustus 2026) | `02_populasi_170/dataset_170.csv` |

Catatan angka 237: angka ini adalah jumlah pasal POJK 40/2024 (237 pasal, `15_aturan/POJK_40_2024_237_pasal.xlsx`), bukan jumlah entitas. Jumlah penyelenggara yang pernah tercantum di Direktori OJK 2018-2026 adalah 170, dan semuanya ada di data ini dalam versi tanpa sensor dan tersensor.

## Profil 120 entitas (`03_profil_hasil_gabung/120/isian_profil_120.json`)

Jumlah isian berbukti: 3311. Yang punya PDF bukti: 3311. Isian yang tidak ditemukan di sumber publik dibiarkan kosong dan dicatat jejak penelusurannya (`penelusuran_isian_kosong`). Isian tidak pernah ditebak.

| Isian | gagal (n=30) | sukses (n=90) |
|---|---|---|
| deskripsi_singkat | 30 | 90 |
| segmen | 27 | 90 |
| calon_pelanggan_awal | 27 | 90 |
| produk | 27 | 90 |
| layanan | 27 | 90 |
| saluran | 30 | 90 |
| wilayah | 24 | 89 |
| jenis_pendanaan | 30 | 90 |
| pendapatan | 19 | 87 |
| biaya | 21 | 90 |
| tenor_dan_plafon | 23 | 88 |
| rencana_gagal_bayar | 24 | 90 |
| rencana_data | 24 | 90 |
| rencana_sdm | 20 | 89 |
| tahun_berdiri | 15 | 73 |
| alamat_kantor | 24 | 90 |
| pemegang_saham | 6 | 67 |
| modal_disetor_aktual | 1 | 47 |
| kinerja_penyaluran | 11 | 68 |
| tkb90 | 16 | 59 |
| sertifikasi | 5 | 52 |
| keanggotaan_asosiasi | 13 | 87 |
| mitra_kerja_sama | 13 | 69 |
| kontak_pengaduan | 23 | 90 |
| laporan_keuangan | 5 | 65 |
| riwayat_perusahaan | 29 | 0 |
| direksi_komisaris | 14 | 82 |
| akta_pendirian | 1 | 27 |
| putusan_pengadilan | 4 | 0 |
| badan_hukum | 30 | 90 |
| tanggal_izin_usaha | 8 | 90 |
| modal_disetor | 30 | 90 |
| pendaftaran_pse | 30 | 90 |
| alasan_keluar_resmi_ojk | 29 | 0 |

## Profil 50 entitas (`03_profil_hasil_gabung/50/isian_profil_50.json`)

Jumlah isian berbukti: 968. Yang punya PDF bukti: 968. Isian yang tidak ditemukan di sumber publik dibiarkan kosong dan dicatat jejak penelusurannya (`penelusuran_isian_kosong`). Isian tidak pernah ditebak.

| Isian | aktif_tambahan (n=4) | keluar_tambahan (n=46) |
|---|---|---|
| deskripsi_singkat | 4 | 42 |
| segmen | 4 | 33 |
| calon_pelanggan_awal | 4 | 27 |
| produk | 4 | 36 |
| layanan | 4 | 39 |
| saluran | 4 | 44 |
| wilayah | 4 | 32 |
| jenis_pendanaan | 4 | 42 |
| pendapatan | 4 | 23 |
| biaya | 4 | 30 |
| tenor_dan_plafon | 4 | 28 |
| rencana_gagal_bayar | 4 | 32 |
| rencana_data | 4 | 32 |
| rencana_sdm | 4 | 24 |
| tahun_berdiri | 4 | 16 |
| alamat_kantor | 4 | 36 |
| pemegang_saham | 4 | 3 |
| modal_disetor_aktual | 3 | 3 |
| kinerja_penyaluran | 4 | 9 |
| tkb90 | 4 | 21 |
| sertifikasi | 2 | 4 |
| keanggotaan_asosiasi | 0 | 3 |
| mitra_kerja_sama | 4 | 10 |
| kontak_pengaduan | 2 | 33 |
| laporan_keuangan | 3 | 3 |
| riwayat_perusahaan | 0 | 46 |
| direksi_komisaris | 4 | 13 |
| akta_pendirian | 1 | 4 |
| putusan_pengadilan | 0 | 1 |
| badan_hukum | 4 | 46 |
| tanggal_izin_usaha | 4 | 1 |
| modal_disetor | 4 | 46 |
| pendaftaran_pse | 4 | 46 |
| alasan_keluar_resmi_ojk | 0 | 44 |

## Bukti offline

- Berkas sumber teks (txt; baris pertama = URL sumber): **2563**
- PDF bukti per berkas sumber (`05_bukti_pdf/<KODE>/`): **3985**, terdiri atas PDF asli, cetakan halaman web (kepala halaman memuat URL dan tanggal cetak), dan cetakan teks unduhan yang memuat SHA-256 berkas txt
- Dokumen resmi penyelenggara (laporan keuangan, RIPLAY, laporan tahunan): **223** PDF
- Direktori OJK 2018-2026 (PDF + txt) dan halaman/pengumuman ojk.go.id: `07_ojk_go_id/`
- PSE Lingkup Privat Komdigi (tangkapan layar + txt + PDF) untuk 170 entitas: `08_pse_komdigi/`
- Bahan mentah asli (HTML/PDF persis seperti diterima browser agen, sebelum diubah ke txt): **1240** berkas di `18_bahan_mentah_asli_html_pdf/<KODE>/`
- Situs yang memblokir otomatisasi (captcha, blokir referer, Error 522) diminta ke pengguna untuk diunduh manual dengan browser fisik. Antrean permintaan, status, dan salinan asli unduhannya ada di `19_unduhan_manual_browser_fisik/` (`permintaan.json`, `serapan.json`, folder `asli/`). Hasil yang berhasil diserap menjadi berkas `<KODE>__manual_*.txt` di `04_sumber_halaman_teks/`.

## Cara memeriksa satu isian

1. Buka `03_profil_hasil_gabung/120/isian_profil_120.json`, cari kode entitas, misalnya `S031`.
2. Setiap isian memuat `kutipan`, `url`, `berkas` (txt), `bukti_pdf`, dan `sha256_txt`.
3. Buka berkas txt di `04_sumber_halaman_teks/`: kutipan ada persis di dalamnya, dan baris pertamanya adalah URL sumber.
4. Buka PDF di `05_bukti_pdf/<KODE>/` untuk tampilan dokumen atau halaman aslinya.
5. Cocokkan sidik berkas dengan `MANIFEST_SHA256.csv` (PowerShell: `Get-FileHash <berkas> -Algorithm SHA256`).

## Data uji 18 entitas

- Tanpa sensor: `data-mentah-lengkap-tanpa-sensor/16_data_uji_18_entitas/` (S001-S010 sukses, G001-G008 gagal).
- Tersensor: `uji-buta-tersensor/data_uji_18_entitas/` (kode samaran ENT-xxx). Kunci kode samaran hanya ada di versi tanpa sensor (`17_kunci_uji_buta/`), jangan diberikan ke penilai uji buta.
