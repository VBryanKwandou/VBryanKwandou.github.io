import sys, os, json, time, re, urllib.parse
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
SP = sys.argv[1]; OUT = os.path.join(SP, 'ojk_halaman', 'cari_manual_3'); os.makedirs(OUT, exist_ok=True)
NAMA = ['Danakita Data Prima', 'Digital Synergy Technology', 'Semesta Gerakan Persada']
log = {}
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(SP + '/browser/profil_cari', channel='chrome', headless=False, locale='id-ID', viewport={'width': 1300, 'height': 1000})
    pg = ctx.new_page()
    for n in NAMA:
        hasil = []
        for q in [f'"{n}" OJK', f'"{n}" pembatalan tanda terdaftar', f'"{n}" fintech']:
            try:
                pg.goto('https://www.bing.com/search?q=' + urllib.parse.quote(q) + '&setlang=id', timeout=60000, wait_until='domcontentloaded'); time.sleep(4)
                r = pg.eval_on_selector_all('li.b_algo', 'els=>els.map(e=>[(e.querySelector("h2 a")||{}).href||"", (e.querySelector("h2")||{}).innerText||"", (e.querySelector(".b_caption p, .b_lineclamp2, .b_lineclamp3")||{}).innerText||""])')
                for h, t, s in r:
                    if h and h not in [x['url'] for x in hasil]: hasil.append({'q': q, 'url': h, 'judul': t, 'cuplikan': s})
            except Exception as e: print('galat', q, e, flush=True)
        # buka hasil yang menyebut nama
        k = 0
        for x in hasil:
            if k >= 6: break
            if n.lower().split()[0] not in (x['judul'] + x['cuplikan'] + x['url']).lower(): continue
            try:
                pg.goto(x['url'], timeout=60000, wait_until='domcontentloaded'); time.sleep(5)
                tx = pg.inner_text('body')
            except Exception as e: x['buka'] = 'galat ' + str(e)[:100]; continue
            if n.lower() not in tx.lower(): x['buka'] = 'nama tidak ada di halaman'; continue
            k += 1; fn = re.sub(r'[^A-Za-z0-9]+', '_', n) + f'__{k:02d}.txt'
            open(os.path.join(OUT, fn), 'w', encoding='utf-8').write('Sumber: ' + pg.url + '\nDiakses langsung: ' + time.strftime('%Y-%m-%d') + ' (Chrome)\nJudul: ' + x['judul'] + '\n\n' + tx)
            i = tx.lower().find(n.lower()); x['berkas'] = fn; x['konteks'] = tx[max(0, i - 400): i + 400]
            print(n, 'SIMPAN', pg.url, flush=True)
        log[n] = hasil
        json.dump(log, open(os.path.join(OUT, '_log.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    ctx.close()
print('SELESAI', {k: sum(1 for x in v if 'berkas' in x) for k, v in log.items()})
