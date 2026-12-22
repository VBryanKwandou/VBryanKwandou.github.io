# Rayapi halaman Direktori LPBBTI di ojk.go.id dengan Chrome asli (situs memblokir akses otomatis biasa).
import sys, time, json, re, os
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
SP = sys.argv[1]; OUT = os.path.join(SP, 'ojk_halaman', 'langsung'); os.makedirs(OUT, exist_ok=True)
LIST = ['https://ojk.go.id/id/kanal/iknb/data-dan-statistik/direktori/fintech/Default.aspx']
RX = re.compile(r'[^\n]{0,400}(pembatalan|dibatalkan|membatalkan|batalkan|pencabutan|dicabut|mencabut|mengembalikan|dikembalikan|pengembalian)[^\n]{0,700}', re.I)
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(SP + '/browser/profil_chrome', channel='chrome', headless=False, locale='id-ID', viewport={'width': 1300, 'height': 900})
    pg = ctx.new_page()
    items = {}
    for L in LIST:
        pg.goto(L, timeout=90000); time.sleep(5)
        for n in range(1, 30):
            got = pg.eval_on_selector_all('a', 'els=>els.map(e=>[e.innerText.trim(),e.href])')
            new = 0
            for t, h in got:
                if re.search(r'(direktori|penyelenggara|fintech|daftar).{0,80}(20\d\d)', t, re.I) and '/Pages/' in h and h not in items:
                    items[h] = t; new += 1
            print('daftar hlm', n, 'baru', new, flush=True)
            nxt = pg.locator(f'a:text-is("{n+1}")')
            if nxt.count() == 0: break
            try:
                nxt.first.click(); time.sleep(4)
            except Exception as e:
                print('pager berhenti', e, flush=True); break
    json.dump(items, open(os.path.join(OUT, '_daftar_halaman.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    hasil = []
    for i, (h, t) in enumerate(items.items()):
        fn = os.path.join(OUT, re.sub(r'[^A-Za-z0-9]+', '_', h.split('/Pages/')[-1])[:120] + '.txt')
        if not os.path.isfile(fn):
            try:
                pg.goto(h, timeout=90000); time.sleep(3)
                body = pg.inner_text('body')
                m = body.find(t[:40]) if t else -1
                main = body[m:] if m >= 0 else body
                main = main.split('Otoritas Jasa Keuangan\n\nGedung Sumitro')[0]
                pdfs = pg.eval_on_selector_all('a[href$=".pdf"], a[href*=".pdf"]', 'els=>els.map(e=>e.href)')
                open(fn, 'w', encoding='utf-8').write('Sumber: ' + h + '\nDiakses: ' + time.strftime('%Y-%m-%d') + ' lewat Chrome\nPDF di halaman: ' + ' ; '.join(sorted(set(pdfs))) + '\n\n' + main)
            except Exception as e:
                print('gagal', h, e, flush=True); continue
        txt = open(fn, encoding='utf-8').read()
        kal = sorted(set(m.group(0).strip() for m in RX.finditer(txt)))
        hasil.append({'judul': t, 'url': h, 'berkas_teks': os.path.basename(fn), 'kalimat': kal})
        print(i, len(kal), t[:80], flush=True)
    json.dump(hasil, open(os.path.join(OUT, '_kalimat_pembatalan.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    ctx.close()
print('SELESAI', len(hasil), flush=True)
