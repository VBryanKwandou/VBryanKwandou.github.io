"""Cek ulang angka di README: python _cek_angka.py (dijalankan di folder data-ojk).

Membaca baris JUMLAH Tabel 6 (penyaluran per lokasi) dan Tabel 9 (outstanding dan
TWP90 per lokasi) langsung dari XML di dalam tiap xlsx, tanpa pustaka tambahan.
Berkas 2023-2025 punya 13 kolom bulan (Desember tahun sebelumnya + Januari-Desember),
jadi yang dijumlahkan selalu 12 bulan terakhir.
"""
import glob
import os
import re
import zipfile
from xml.etree import ElementTree as ET

M = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NUM = re.compile(r"-?[\d.]+(E-?\d+)?")


def sheets(z):
    ss = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("{%s}si" % M):
            ss.append("".join(t.text or "" for t in si.iter("{%s}t" % M)))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    target = {r.get("Id"): r.get("Target").lstrip("/") for r in rels}
    out = {}
    for s in ET.fromstring(z.read("xl/workbook.xml")).iter("{%s}sheet" % M):
        t = target[s.get("{%s}id" % R)]
        out[s.get("name").strip()] = t if t.startswith("xl/") else "xl/" + t
    return ss, out


def jumlah(z, ss, path):
    for row in ET.fromstring(z.read(path)).iter("{%s}row" % M):
        vals = []
        for c in row.findall("{%s}c" % M):
            v = c.find("{%s}v" % M)
            if v is None:
                vals.append("")
            else:
                vals.append(ss[int(v.text)] if c.get("t") == "s" else v.text)
        if any(x.strip().upper() == "JUMLAH" for x in vals):
            return [float(x) for x in vals if NUM.fullmatch(x)]
    raise ValueError("baris JUMLAH tidak ada di " + path)


here = os.path.dirname(os.path.abspath(__file__))
print("Tahun | Penyaluran Jan-Des (miliar Rp) | Outstanding Des (miliar Rp) | TWP90 Des")
for p in sorted(glob.glob(os.path.join(here, "Statistik_LPBBTI_Desember_*.xlsx"))):
    z = zipfile.ZipFile(p)
    ss, sh = sheets(z)
    t6 = jumlah(z, ss, sh["6"])[-24:]
    t9 = jumlah(z, ss, sh["9"])[-3:]
    tahun = re.search(r"(\d{4})", os.path.basename(p)).group(1)
    print("%s | %.1f | %.1f | %.2f%%" % (tahun, sum(t6[1::2]), t9[1], t9[2] * 100))
