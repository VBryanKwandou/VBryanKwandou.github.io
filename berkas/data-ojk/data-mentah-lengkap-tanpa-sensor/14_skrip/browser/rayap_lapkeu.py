# Putaran 2 situs resmi: buka halaman "laporan keuangan / tata kelola / publikasi" yang sudah ditemukan, ambil SEMUA tautan dokumen
# (termasuk "Lihat dokumen", tanpa akhiran .pdf, atau lewat klik unduhan), simpan PDF yang belum ada.
import sys, os, re, json, time, hashlib, urllib.parse, glob
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
SP = sys.argv[1]; KODE = sys.argv[2].split(',')
SH = os.path.join(SP, 'sumber_halaman'); DOK = os.path.join(SP, 'dokumen_resmi')
logs = {}
for f in glob.glob(os.path.join(SP, 'browser', 'log_situs_*.json')):
    for k, v in json.load(open(f, encoding='utf-8')).items():
        if v.get('selesai'): logs[k] = v
LAP = re.compile(r'lapor|keuangan|financial|audit|tahunan|annual|publikasi|tata.?kelola|gcg|investor|riplay|tkb|kinerja', re.I)
DOC = re.compile(r'lapor|keuangan|financial|audit|tahunan|annual|statement|neraca|lk[ _-]?20|20\d\d|lihat|unduh|download|dokumen|view|pdf', re.I)
out = {}
lp = os.path.join(SP, 'browser', 'log_lapkeu.json')
if os.path.isfile(lp): out = json.load(open(lp, encoding='utf-8'))
def simpan(k, url, b, judul):
    h = hashlib.sha256(b).hexdigest()
    od = os.path.join(DOK, k); os.makedirs(od, exist_ok=True)
    for f in glob.glob(os.path.join(od, '*.pdf')):
        if hashlib.sha256(open(f, 'rb').read()).hexdigest() == h: return None
    n = len(glob.glob(os.path.join(od, 'lk2_*.pdf'))) + 1
    nm = re.sub(r'[^A-Za-z0-9._-]+', '_', urllib.parse.unquote(url.split('?')[0].rsplit('/', 1)[-1]))[:80] or 'dokumen'
    fp = os.path.join(od, f'lk2_{n:02d}_{nm}' + ('' if nm.lower().endswith('.pdf') else '.pdf')); open(fp, 'wb').write(b)
    try:
        import fitz
        d = fitz.open(fp); tx = '\n'.join(x.get_text() for x in d); hal = len(d); d.close()
    except Exception: tx, hal = '', 0
    tf = os.path.join(SH, f'{k}__lk2_{n:02d}.txt')
    open(tf, 'w', encoding='utf-8').write('Sumber: ' + url + '\nDiakses langsung: ' + time.strftime('%Y-%m-%d') + ' (Chrome)\nJudul tautan: ' + judul + '\n\n' + (tx.strip() or '[PDF berupa gambar tanpa lapisan teks]'))
    return {'url': url, 'judul': judul, 'pdf': os.path.relpath(fp, SP).replace('\\', '/'), 'teks': os.path.basename(tf), 'halaman': hal, 'karakter': len(tx)}
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(SP + '/browser/profil_lapkeu', channel='chrome', headless=False, locale='id-ID', viewport={'width': 1300, 'height': 1000}, accept_downloads=True)
    ctx.set_default_timeout(40000)
    for k in KODE:
        if out.get(k, {}).get('selesai') or k not in logs: continue
        dom = logs[k].get('domain', '')
        pages = [h['url'] for h in logs[k].get('halaman', []) if 'url' in h and LAP.search(h.get('url', '') + ' ' + h.get('judul_tautan', ''))]
        if not pages: pages = [h['url'] for h in logs[k].get('halaman', []) if 'url' in h][:1]
        ent = {'halaman_dibuka': pages[:5], 'pdf': [], 'selesai': False}
        pg = ctx.new_page(); seen = set()
        for u in pages[:5]:
            try: pg.goto(u, timeout=60000, wait_until='domcontentloaded'); time.sleep(5)
            except Exception: continue
            # buka tab/akordeon yang menyembunyikan tautan
            for sel in ['text=/laporan keuangan/i', 'text=/financial/i', 'text=/tahun/i']:
                try: pg.locator(sel).first.click(timeout=2000); time.sleep(1)
                except Exception: pass
            links = pg.eval_on_selector_all('a[href]', 'els=>els.map(e=>[(e.innerText||e.title||"").trim().slice(0,100),e.href])')
            for t, h in links:
                if not h.startswith('http') or h in seen: continue
                if not (re.search(r'\.pdf($|\?)', h, re.I) or (DOC.search(t + ' ' + h) and re.search(r'drive\.google|/download|/file|/storage|/uploads|/wp-content|/media|/assets|/document|/files|s3\.|cloudfront|blob', h, re.I))): continue
                if not LAP.search(t + ' ' + h + ' ' + u) and not re.search(r'\.pdf', h, re.I): continue
                seen.add(h)
                if len(seen) > 30: break
                hh = h
                m = re.search(r'drive\.google\.com/file/d/([^/]+)', h)
                if m: hh = 'https://drive.google.com/uc?export=download&id=' + m.group(1)
                try: r = ctx.request.get(hh, timeout=90000); b = r.body()
                except Exception: continue
                if b[:5] != b'%PDF-' or len(b) > 45e6: continue
                rec = simpan(k, h, b, t)
                if rec: ent['pdf'].append(rec); print(k, 'PDF', rec['pdf'], rec['halaman'], 'hal', flush=True)
        ent['selesai'] = True; out[k] = ent; pg.close()
        json.dump(out, open(lp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(k, dom, 'pdf baru', len(ent['pdf']), flush=True)
    ctx.close()
print('SELESAI', sum(len(v['pdf']) for v in out.values()), 'PDF baru')
