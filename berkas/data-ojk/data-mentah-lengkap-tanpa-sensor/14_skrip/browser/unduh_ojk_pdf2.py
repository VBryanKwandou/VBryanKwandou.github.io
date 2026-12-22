# Unduh PDF ojk.go.id dari DALAM halaman (fetch di tab yang sudah lolos pengaman situs), simpan PDF + teks.
import sys, os, json, time, re, base64, urllib.parse
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
SP = sys.argv[1]; OUT = os.path.join(SP, 'ojk_halaman', 'pdf_pengumuman'); os.makedirs(OUT, exist_ok=True)
URLS = [
 'https://ojk.go.id/id/berita-dan-kegiatan/pengumuman/Documents/Pengumuman%20PT%20Qreditt%20Indonesia%20Satu.pdf',
 'https://ojk.go.id/id/berita-dan-kegiatan/pengumuman/Documents/PENG%20PENCABUTAN%20IZIN%20USAHA%20PERUSAHAAN%20PENYELENGGARA%20LPBBTI%20PT%20AKUR%20DANA%20ABADI.pdf',
 'https://ojk.go.id/id/berita-dan-kegiatan/pengumuman/Documents/PENG%20-PENCABUTAN%20IZIN%20USAHA%20PERUSAHAAN%20PENYELENGGARA%20LAYANAN%20PENDANAAN%20BERSAMA%20BERBASIS%20TI%20PT%20DANAFIX%20ONLINE%20INDONESIA.pdf',
 'https://ojk.go.id/id/berita-dan-kegiatan/pengumuman/Documents/PENG%20OJK%20Cabut%20Izin%20Usaha%20Penyelenggara%20Layanan%20Pendanaan%20Bersama%20Berbasis%20Teknologi%20Informasi%20PT%20Tani%20Fund%20Madani%20Indonesia.pdf',
 'https://ojk.go.id/id/berita-dan-kegiatan/pengumuman/Documents/PENG-37%20PENCABUTAN%20IZIN%20USAHA%20PENYELENGGARA%20LPBBTI%20PT%20INVESTREE%20RADHIKA%20JAYA.pdf',
]
log = []
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(SP + '/browser/profil_chrome', channel='chrome', headless=False, locale='id-ID', viewport={'width': 1300, 'height': 1000})
    pg = ctx.new_page()
    pg.goto('https://ojk.go.id/id/berita-dan-kegiatan/pengumuman/Default.aspx', timeout=120000, wait_until='domcontentloaded'); time.sleep(8)
    for u in URLS:
        try:
            b64 = pg.evaluate("""async (u) => { const r = await fetch(u, {credentials:'include'}); const b = new Uint8Array(await r.arrayBuffer());
                let s=''; for (let i=0;i<b.length;i+=32768) s += String.fromCharCode.apply(null, b.subarray(i,i+32768)); return [r.status, r.headers.get('content-type'), btoa(s)]; }""", u)
            st, ct, data = b64; b = base64.b64decode(data)
            if b[:5] != b'%PDF-': log.append({'url': u, 'status': 'bukan PDF', 'http': st, 'ct': ct, 'awal': b[:120].decode('latin1')}); print('gagal', u[-60:], st, ct, flush=True); continue
            nm = 'ojk__' + re.sub(r'[^A-Za-z0-9._-]+', '_', urllib.parse.unquote(u.rsplit('/', 1)[-1]))[:150]
            fp = os.path.join(OUT, nm); open(fp, 'wb').write(b)
            import fitz
            d = fitz.open(fp); tx = '\n'.join(x.get_text() for x in d); hal = len(d); d.close()
            open(fp[:-4] + '.txt', 'w', encoding='utf-8').write('Sumber: ' + u + '\nDiakses langsung: ' + time.strftime('%Y-%m-%d') + ' (Chrome)\n\n' + tx)
            log.append({'url': u, 'berkas': nm, 'halaman': hal, 'karakter': len(tx)}); print('ok', nm, hal, len(tx), flush=True)
        except Exception as e:
            log.append({'url': u, 'status': 'galat ' + str(e)[:200]}); print('galat', e, flush=True)
        time.sleep(3)
    ctx.close()
json.dump(log, open(os.path.join(OUT, '_log2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('SELESAI', len([x for x in log if 'berkas' in x]))
