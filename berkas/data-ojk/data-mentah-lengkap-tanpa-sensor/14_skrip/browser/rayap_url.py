import sys, time, os, re
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
SP = sys.argv[1]; LST = sys.argv[2]; OUT = os.path.join(SP, 'ojk_halaman', 'langsung')
urls = [u.strip() for u in open(LST, encoding='utf-8') if u.strip()]
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(SP + '/browser/profil_chrome', channel='chrome', headless=False, locale='id-ID', viewport={'width': 1300, 'height': 900})
    pg = ctx.new_page(); ok = 0
    for u in urls:
        fn = os.path.join(OUT, re.sub(r'[^A-Za-z0-9]+', '_', u.split('/Pages/')[-1])[:120] + '.txt')
        if os.path.isfile(fn): continue
        try:
            pg.goto(u.replace('https://www.ojk.go.id', 'https://ojk.go.id'), timeout=90000); time.sleep(3)
            body = pg.inner_text('body')
            if 'Request Rejected' in body or 'tidak ditemukan' in body.lower()[:400] or len(body) < 500: print('kosong', u, flush=True); continue
            t0 = pg.title(); m = body.find(t0[:40]) if t0 else -1
            main = (body[m:] if m >= 0 else body).split('Otoritas Jasa Keuangan\n\nGedung Sumitro')[0]
            pdfs = pg.eval_on_selector_all('a[href*=".pdf"]', 'els=>els.map(e=>e.href)')
            open(fn, 'w', encoding='utf-8').write('Sumber: ' + pg.url + '\nDiakses: ' + time.strftime('%Y-%m-%d') + ' lewat Chrome\nPDF di halaman: ' + ' ; '.join(sorted(set(pdfs))) + '\n\n' + main)
            ok += 1; print('ok', t0[:90], flush=True)
        except Exception as e:
            print('gagal', u, str(e)[:100], flush=True)
    ctx.close()
print('SELESAI', ok, flush=True)
