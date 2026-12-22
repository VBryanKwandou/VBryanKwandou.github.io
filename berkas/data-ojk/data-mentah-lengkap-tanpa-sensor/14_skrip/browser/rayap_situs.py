# Buka situs resmi penyelenggara (yang masih hidup) dengan Chrome asli; ambil halaman profil/biaya/manajemen/laporan,
# unduh PDF laporan keuangan/RIPLAY/TKB, simpan teks + tangkapan layar. Hasil = sumber_halaman/<KODE>__live_*.txt dan dokumen_resmi/<KODE>/live_*.pdf
import sys, os, re, json, csv, time, urllib.parse
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
SP = sys.argv[1]; GRUP = sys.argv[2] if len(sys.argv) > 2 else 'sukses'
SH = os.path.join(SP, 'sumber_halaman'); DOK = os.path.join(SP, 'dokumen_resmi'); SHOT = os.path.join(SP, 'tangkapan_situs')
os.makedirs(SHOT, exist_ok=True)
rows = [r for r in csv.DictReader(open(os.environ.get('DATASET_CSV') or os.path.join(SP, 'dataset_90_30', 'dataset_90_sukses_30_gagal.csv'), encoding='utf-8-sig')) if r['label'] == GRUP]
BAG = sys.argv[3] if len(sys.argv) > 3 else '0/1'
bi, bn = map(int, BAG.split('/'))
rows = [r for i, r in enumerate(rows) if i % bn == bi]
import glob as _g
sudah = {}
for f in _g.glob(os.path.join(SP, 'browser', f'log_situs_{GRUP}*.json')):
    try: sudah.update({k: v for k, v in json.load(open(f, encoding='utf-8')).items() if v.get('selesai')})
    except Exception: pass
lp = os.path.join(SP, 'browser', f'log_situs_{GRUP}_{bi}of{bn}.json')
log = json.load(open(lp, encoding='utf-8')) if os.path.isfile(lp) else {}
for k in sudah: log.setdefault(k, sudah[k])
KW = re.compile(r'tentang|about|profil|perusahaan|manajemen|direksi|team|tim|karir|career|biaya|fee|bunga|tarif|harga|produk|layanan|pinjam|pendana|lender|borrower|faq|tanya|bantuan|syarat|ketentuan|terms|privasi|privacy|keamanan|lapor|keuangan|financial|tkb|riplay|ringkasan|risiko|risk|tata.?kelola|gcg|kinerja|investor|publikasi|pengaduan|hubungi|kontak', re.I)
PDFKW = re.compile(r'lapor|keuangan|financial|annual|tahunan|audit|riplay|ringkasan|tkb|sustainab|keberlanjutan|gcg|tata.?kelola|statement', re.I)

def dom(s):
    s = (s or '').strip().lower(); s = re.sub(r'^https?://', '', s).split('/')[0]
    return s if '.' in s else ''

with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(SP + '/browser/profil_situs_' + GRUP + '_' + str(bi), channel='chrome', headless=False, locale='id-ID', viewport={'width': 1300, 'height': 1000}, accept_downloads=True)
    ctx.set_default_timeout(45000)
    for r in rows:
        k = r['kode']
        if log.get(k, {}).get('selesai'): continue
        d = dom(r['situs']); ent = {'domain': d, 'halaman': [], 'pdf': [], 'selesai': False}
        if not d: ent.update(selesai=True, catatan='tanpa domain'); log[k] = ent; continue
        pg = ctx.new_page()
        try:
            pg.goto('https://' + d, timeout=60000, wait_until='domcontentloaded'); time.sleep(4)
        except Exception as e:
            try: pg.goto('http://' + d, timeout=60000, wait_until='domcontentloaded'); time.sleep(4)
            except Exception as e2: ent.update(selesai=True, catatan='situs tidak bisa dibuka: ' + str(e2)[:120]); log[k] = ent; pg.close(); json.dump(log, open(lp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); continue
        home = pg.url; base = dom(home)
        root = '.'.join(base.split('.')[-3:]) if base.endswith(('.co.id', '.or.id', '.web.id')) else '.'.join(base.split('.')[-2:])
        try: pg.screenshot(path=os.path.join(SHOT, f'{k}_beranda.png'), timeout=30000)
        except Exception: pass
        try: links = pg.eval_on_selector_all('a[href]', 'els=>els.map(e=>[e.innerText.trim().slice(0,80),e.href])')
        except Exception:
            time.sleep(4)
            try: links = pg.eval_on_selector_all('a[href]', 'els=>els.map(e=>[e.innerText.trim().slice(0,80),e.href])')
            except Exception: links = []
        cand = []; pdfs = []
        for t, h in links:
            if not h.startswith('http') or root not in dom(h): continue
            h = h.split('#')[0]
            if re.search(r'\.pdf($|\?)', h, re.I):
                if PDFKW.search(t + ' ' + h): pdfs.append((t, h))
            elif KW.search(t + ' ' + h) and h not in [c[1] for c in cand] and h.rstrip('/') != home.rstrip('/'):
                cand.append((t, h))
        pages = [('beranda', home)] + cand[:14]
        n = 0
        for t, h in pages:
            try:
                if h != pg.url: pg.goto(h, timeout=45000, wait_until='domcontentloaded'); time.sleep(3)
                body = pg.inner_text('body')
            except Exception as e:
                ent['halaman'].append({'url': h, 'status': 'gagal'}); continue
            if len(body) < 200: continue
            n += 1
            fn = os.path.join(SH, f'{k}__live_{n:02d}.txt')
            open(fn, 'w', encoding='utf-8').write('Sumber: ' + pg.url + '\nDiakses langsung: ' + time.strftime('%Y-%m-%d') + ' (Chrome)\n\n' + body[:80000])
            if n <= 6:
                try: pg.screenshot(path=os.path.join(SHOT, f'{k}_live_{n:02d}.png'), timeout=30000)
                except Exception: pass
            ent['halaman'].append({'url': pg.url, 'judul_tautan': t, 'teks': os.path.basename(fn), 'karakter': len(body)})
            try: _lk = pg.eval_on_selector_all('a[href]', 'els=>els.map(e=>[e.innerText.trim().slice(0,80),e.href])')
            except Exception: _lk = []
            for tt, hh in _lk:
                if re.search(r'\.pdf($|\?)', hh, re.I) and PDFKW.search(tt + ' ' + hh) and hh not in [x[1] for x in pdfs]: pdfs.append((tt, hh))
        od = os.path.join(DOK, k); m = 0
        for t, h in pdfs[:8]:
            try:
                resp = ctx.request.get(h, timeout=90000); b = resp.body()
            except Exception as e:
                ent['pdf'].append({'url': h, 'status': 'gagal unduh'}); continue
            if b[:5] != b'%PDF-' or len(b) > 40e6:
                ent['pdf'].append({'url': h, 'status': 'bukan PDF/terlalu besar'}); continue
            os.makedirs(od, exist_ok=True); m += 1
            nm = re.sub(r'[^A-Za-z0-9._-]+', '_', urllib.parse.unquote(h.split('?')[0].rsplit('/', 1)[-1]))[:90]
            fp = os.path.join(od, f'live_{m:02d}_{nm}' + ('' if nm.lower().endswith('.pdf') else '.pdf'))
            open(fp, 'wb').write(b)
            try:
                import fitz
                doc = fitz.open(fp); tx = '\n'.join(x.get_text() for x in doc); hal = len(doc); doc.close()
            except Exception:
                tx = ''; hal = 0
            tf = os.path.join(SH, f'{k}__live_pdf_{m:02d}.txt')
            open(tf, 'w', encoding='utf-8').write('Sumber: ' + h + '\nDiakses langsung: ' + time.strftime('%Y-%m-%d') + ' (Chrome)\nJudul tautan: ' + t + '\n\n' + (tx.strip() or '[PDF berupa gambar tanpa lapisan teks]'))
            ent['pdf'].append({'url': h, 'judul_tautan': t, 'pdf': os.path.relpath(fp, SP).replace('\\', '/'), 'teks': os.path.basename(tf), 'halaman': hal, 'karakter': len(tx)})
        ent['selesai'] = True; log[k] = ent; pg.close()
        print(k, d, 'halaman', n, 'pdf', m, flush=True)
        json.dump(log, open(lp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    ctx.close()
print('SELESAI', GRUP, sum(len(v.get('halaman', [])) for v in log.values()), 'halaman', sum(len([x for x in v.get('pdf', []) if 'pdf' in x]) for v in log.values()), 'pdf', flush=True)
