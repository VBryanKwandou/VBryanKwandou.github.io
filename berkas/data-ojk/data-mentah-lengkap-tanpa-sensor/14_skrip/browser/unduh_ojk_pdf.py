# Unduh PDF pengumuman resmi dari ojk.go.id lewat Chrome asli (curl ditolak "Request Rejected").
# Juga cari nama yang belum punya kalimat resmi di mesin pencari OJK lalu unduh PDF "Pengumuman ..." yang muncul.
import sys, os, json, time, re, urllib.parse
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
SP = sys.argv[1]; OUT = os.path.join(SP, 'ojk_halaman', 'pdf_pengumuman'); os.makedirs(OUT, exist_ok=True)
NAMA = ['Danafix', 'Tani Fund', 'TaniFund', 'Akur Dana', 'Semangat Gotong Royong', 'Investree', 'Ringan', 'Danakita', 'Digital Synergy', 'Semesta Gerakan Persada', 'Qreditt']
URLS = ['https://ojk.go.id/id/berita-dan-kegiatan/pengumuman/Documents/Pengumuman%20PT%20Qreditt%20Indonesia%20Satu.pdf']
log = {'cari': {}, 'unduh': []}
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(SP + '/browser/profil_ojk_pdf', channel='chrome', headless=False, locale='id-ID', viewport={'width': 1300, 'height': 1000})
    ctx.set_default_timeout(60000)
    pg = ctx.new_page(); pg.goto('https://ojk.go.id/id/Default.aspx', timeout=90000); time.sleep(5)
    for n in NAMA:
        u = 'https://ojk.go.id/id/_layouts/15/osssearchresults.aspx?k=' + urllib.parse.quote('"' + n + '" pengumuman')
        try:
            pg.goto(u, timeout=90000); time.sleep(6)
            links = pg.eval_on_selector_all('a[href]', 'els=>els.map(e=>[e.innerText.trim().slice(0,150),e.href])')
            hits = [(t, h) for t, h in links if re.search(r'\.pdf', h, re.I) and re.search(r'pengumuman|pencabutan|pembatalan', t + h, re.I)]
            log['cari'][n] = hits
            for t, h in hits:
                if n.split()[0].lower() in (t + h).lower() and h.split('#')[0] not in URLS: URLS.append(h.split('#')[0])
            print('cari', n, len(hits), flush=True)
        except Exception as e:
            log['cari'][n] = 'galat: ' + str(e)[:150]
    for h in URLS:
        try:
            r = ctx.request.get(h, timeout=90000); b = r.body()
            if b[:5] != b'%PDF-': log['unduh'].append({'url': h, 'status': 'bukan PDF', 'http': r.status}); continue
            nm = re.sub(r'[^A-Za-z0-9._-]+', '_', urllib.parse.unquote(h.rsplit('/', 1)[-1]))[:120]
            fp = os.path.join(OUT, nm); open(fp, 'wb').write(b)
            import fitz
            d = fitz.open(fp); tx = '\n'.join(x.get_text() for x in d); d.close()
            open(fp[:-4] + '.txt', 'w', encoding='utf-8').write('Sumber: ' + h + '\nDiakses langsung: ' + time.strftime('%Y-%m-%d') + ' (Chrome)\n\n' + tx)
            log['unduh'].append({'url': h, 'berkas': nm, 'karakter': len(tx)}); print('unduh', nm, len(tx), flush=True)
        except Exception as e:
            log['unduh'].append({'url': h, 'status': 'galat ' + str(e)[:150]})
    ctx.close()
json.dump(log, open(os.path.join(OUT, '_log.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('SELESAI', len([x for x in log['unduh'] if 'berkas' in x]), 'PDF')
