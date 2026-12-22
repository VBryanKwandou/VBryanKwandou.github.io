# Tugas: isi profil usaha penyelenggara fintech lending dari sumber arsip

Folder kerja (sebut SP): C:\Users\arche\AppData\Local\Temp\claude\038b86d2da2ad2fd\e04648be-d60e-4b3c-88f7-b4d82df24a62\scratchpad

Sumber per entitas (kode misalnya S011 atau G009):
- `SP\dataset_90_30\entitas\<KODE>_*.txt` : data Direktori OJK + teks halaman depan situs (arsip Wayback)
- `SP\sumber_halaman\<KODE>__*.txt` : halaman lain situs itu dari arsip Wayback (tentang, FAQ, biaya, syarat, privasi, dll.). Baris pertama tiap berkas = `Sumber: <URL arsip>`.

Kalau sumber sebuah entitas terlalu tipis, boleh ambil paling banyak 3 halaman tambahan dari Wayback untuk domain yang sama:
`curl -s "http://web.archive.org/cdx/search/cdx?url=<domain>/*&filter=statuscode:200&filter=mimetype:text/html&collapse=urlkey&output=json&limit=500&fl=timestamp,original"` lalu unduh `https://web.archive.org/web/<timestamp>id_/<original>`, ubah ke teks, dan SIMPAN ke `SP\sumber_halaman\<KODE>__tambahan_<n>.txt` dengan baris pertama `Sumber: https://web.archive.org/web/<timestamp>/<original>` lalu baris kosong lalu teksnya. Jangan buka situs lain, jangan login, jangan hubungi siapa pun.

## Isian (14) yang dicari
deskripsi_singkat, segmen, calon_pelanggan_awal, produk, layanan, saluran, wilayah, jenis_pendanaan (konsumen / produktif-UMKM / campuran / syariah), pendapatan (apa yang dibayar peminjam atau pemberi dana ke platform: bunga, biaya layanan, provisi, bagi hasil), biaya (struktur biaya PERUSAHAAN: beban gaji, teknologi, pemasaran, penagihan; BUKAN biaya yang ditagih ke peminjam), tenor_dan_plafon, rencana_gagal_bayar (penilaian kredit, asuransi/proteksi, penagihan), rencana_data (perlindungan data pribadi), rencana_sdm (direksi, jumlah karyawan, tim).

## Aturan wajib
1. Setiap isian yang diisi WAJIB punya `kutipan` yang tersalin PERSIS (karakter demi karakter, boleh dipotong tapi tidak diubah) dari salah satu berkas sumber, plus `berkas` (nama berkas sumber) dan `url` (baris Sumber berkas itu). Kutipan 1-3 kalimat.
2. `isi` = ringkasan bahasa Indonesia yang setia pada kutipan. Jangan menambah fakta yang tidak ada di kutipan.
3. Tidak ketemu = jangan diisi; masukkan nama isian ke `masih_kosong`. Mengarang = gagal total.
4. Pastikan sumber memang milik entitas itu (nama PT/aplikasi/domain cocok). Halaman parkir domain, halaman judi/iklan, atau situs milik pihak lain: abaikan dan catat di `catatan`.
5. Jangan pakai pengetahuan sendiri tentang perusahaan itu.

## Keluaran
Tulis satu berkas JSON UTF-8: `SP\isian_profil\isian_<NAMA_BATCH>.json` berbentuk
{"batch":"<NAMA_BATCH>","entitas":[{"kode":"S011","nama_pt":"PT ...","fakta":{"segmen":{"isi":"...","kutipan":"...","berkas":"S011__faq.txt","url":"https://web.archive.org/web/..."}},"masih_kosong":["biaya", "..."],"catatan":"..."}]}
Validasi JSON sebelum selesai (misalnya `python -I -c "import json;json.load(open(r'<path>',encoding='utf-8'))"`).
Laporan akhir ke pemanggil: per entitas satu baris "KODE jumlah_isian_terisi/14".
