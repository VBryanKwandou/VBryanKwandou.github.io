import sys, time, os, re, json, urllib.parse
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
SP = sys.argv[1]; OUT = os.path.join(SP, 'ojk_halaman', 'langsung')
q = ['Danakita', 'Qreditt', 'Digital Synergy Technology', 'Semesta Gerakan Persada', 'Tolak Permohonan Izin Danakita']
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(SP + '/browser/profil_chrome', channel='chrome', headless=False, locale='id-ID', viewport={'width': 1300, 'height': 900})
    pg = ctx.new_page(); res = {}
    for k in q:
        for u in ['https://ojk.go.id/id/Pages/Search.aspx?k=' + urllib.parse.quote(k), 'https://ojk.go.id/id/_layouts/15/osssearchresults.aspx?k=' + urllib.parse.quote(k)]:
            try:
                pg.goto(u, timeout=60000); time.sleep(5)
                links = pg.eval_on_selector_all('a[href]', 'els=>els.map(e=>[e.innerText.trim().slice(0,120),e.href])')
                L = [l for l in links if re.search(r'pages/|documents/', l[1], re.I) and re.search(r'batal|tolak|terdaftar|fintech|danakita|qreditt|synergy|semesta', l[0] + l[1], re.I)]
                print(k, u[-40:], len(L)); [print('   ', l[0][:80], '|', l[1]) for l in L[:8]]
                res[k + ' | ' + u] = L
                if L: break
            except Exception as e:
                print(k, 'gagal', str(e)[:80])
    json.dump(res, open(os.path.join(SP, 'ojk_halaman', 'cari_4.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    ctx.close()
