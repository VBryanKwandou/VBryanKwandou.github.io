import sys, os, json, time, re, csv, urllib.parse
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
SP = sys.argv[1]; KODE = sys.argv[2].split(','); SH = os.path.join(SP, 'sumber_halaman')
rows = {r['kode']: r for r in csv.DictReader(open(os.path.join(SP, 'dataset_90_30', 'dataset_90_sukses_30_gagal.csv'), encoding='utf-8-sig'))}
SKIP = re.compile(r'facebook\.com|instagram\.com|twitter\.com|x\.com/|tiktok\.com|youtube\.com|preqin|emis\.com|zoominfo|dnb\.com', re.I)
lp = os.path.join(SP, 'browser', 'log_cari_lemah.json'); log = json.load(open(lp, encoding='utf-8')) if os.path.isfile(lp) else {}
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(SP + '/browser/profil_cari', channel='chrome', headless=False, locale='id-ID', viewport={'width': 1300, 'height': 1000})
    pg = ctx.new_page()
    for k in KODE:
        if k in log: continue
        r = rows[k]; pt = re.sub(r'^PT\.?\s*', '', r['nama_pt'], flags=re.I).strip(); app = (r.get('aplikasi') or '').strip()
        hasil = []
        for q in [f'"{pt}"', f'"{pt}" pinjaman', f'"{app}" pinjaman online OJK' if app else f'"{pt}" fintech OJK']:
            try:
                pg.goto('https://html.duckduckgo.com/html/?q=' + urllib.parse.quote(q) + '&kl=id-id', timeout=60000, wait_until='domcontentloaded'); time.sleep(3)
                for h, t, s in pg.eval_on_selector_all('div.result', 'els=>els.map(e=>[(e.querySelector("a.result__a")||{}).href||"", (e.querySelector("a.result__a")||{}).innerText||"", (e.querySelector(".result__snippet")||{}).innerText||""])'):
                    m = re.search(r'uddg=([^&]+)', h); h = urllib.parse.unquote(m.group(1)) if m else h
                    if h and not SKIP.search(h) and h not in [x['url'] for x in hasil]: hasil.append({'q': q, 'url': h, 'judul': t, 'cuplikan': s})
            except Exception as e: print('galat', k, q, str(e)[:80], flush=True)
        n = 0
        for x in hasil:
            if n >= 6: break
            if pt.lower() not in (x['judul'] + ' ' + x['cuplikan']).lower() and (not app or app.lower() not in (x['judul'] + ' ' + x['cuplikan']).lower()): continue
            try: pg.goto(x['url'], timeout=45000, wait_until='domcontentloaded'); time.sleep(4); tx = pg.inner_text('body')
            except Exception as e: x['buka'] = 'galat'; continue
            if pt.lower() not in tx.lower() and (not app or app.lower() not in tx.lower()): x['buka'] = 'nama tidak ada'; continue
            if re.search(r'slot gacor|togel|judi online', tx, re.I): x['buka'] = 'spam judi'; continue
            n += 1; fn = f'{k}__web_{n:02d}.txt'
            open(os.path.join(SH, fn), 'w', encoding='utf-8').write('Sumber: ' + pg.url + '\nDiakses langsung: ' + time.strftime('%Y-%m-%d') + ' (Chrome, pencarian manual)\nJudul: ' + x['judul'] + '\n\n' + tx)
            x['berkas'] = fn; print(k, 'SIMPAN', fn, pg.url[:90], flush=True)
        log[k] = {'nama_pt': r['nama_pt'], 'aplikasi': app, 'hasil': hasil}
        json.dump(log, open(lp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    ctx.close()
print('SELESAI', {k: sum(1 for x in v['hasil'] if 'berkas' in x) for k, v in log.items()})
