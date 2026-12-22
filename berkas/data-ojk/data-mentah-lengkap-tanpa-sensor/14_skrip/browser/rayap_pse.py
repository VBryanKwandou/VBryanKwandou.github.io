# Cari pendaftaran PSE Lingkup Privat (Komdigi) untuk tiap PT dataset 120, simpan tabel hasil + tangkapan layar.
import sys, time, json, re, os, csv
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
SP = sys.argv[1]; OUT = os.path.join(SP, 'pse_komdigi'); os.makedirs(os.path.join(OUT, 'tangkapan'), exist_ok=True)
rows = list(csv.DictReader(open(os.environ.get('DATASET_CSV') or os.path.join(SP, 'dataset_90_30', 'dataset_90_sukses_30_gagal.csv'), encoding='utf-8-sig')))
hp = os.path.join(OUT, 'pse_120.json')
hasil = json.load(open(hp, encoding='utf-8')) if os.path.isfile(hp) else {}
COLS = ['sistem_elektronik', 'domain', 'pse', 'jenis', 'status', 'tanggal_terdaftar']
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(SP + '/browser/profil_pse', channel='chrome', headless=False, locale='id-ID', viewport={'width': 1300, 'height': 1000})
    pg = ctx.new_page()
    pg.goto('https://pse.komdigi.go.id/pse', timeout=90000); time.sleep(4)
    pg.get_by_text('CARI PSE').first.click(); time.sleep(4)
    for r in rows:
        k = r['kode']
        if k in hasil and hasil[k].get('ok'): continue
        kw = re.sub(r'^PT\.?\s+', '', r['nama_pt'].strip(), flags=re.I)
        kw = re.sub(r'\s*\(.*?\)', '', kw).strip()
        try:
            inp = pg.locator('input').first
            inp.fill(''); inp.fill(kw); inp.press('Enter'); time.sleep(5)
            data = pg.eval_on_selector_all('table tbody tr', 'trs=>trs.map(tr=>[...tr.querySelectorAll("td")].map(td=>td.innerText.trim()))')
            data = [d for d in data if len(d) >= 6]
            rec = [dict(zip(COLS, d[:6])) for d in data]
            # hanya baris yang nama PSE-nya sama dengan PT (abaikan PT lain yang namanya mirip)
            cocok = [x for x in rec if re.sub(r'[^a-z0-9]', '', x['pse'].lower()) == re.sub(r'[^a-z0-9]', '', kw.lower())]
            shot = os.path.join(OUT, 'tangkapan', f'{k}_pse.png')
            pg.screenshot(path=shot, full_page=False)
            hasil[k] = {'ok': True, 'nama_pt': r['nama_pt'], 'kata_kunci': kw, 'semua_baris': rec, 'baris_cocok': cocok,
                        'tangkapan': os.path.relpath(shot, SP).replace('\\', '/'), 'diakses': time.strftime('%Y-%m-%d'), 'url': 'https://pse.komdigi.go.id/pse (menu CARI PSE, kata kunci: ' + kw + ')'}
            print(k, kw, len(rec), 'cocok', len(cocok), flush=True)
        except Exception as e:
            hasil[k] = {'ok': False, 'galat': str(e)[:200]}; print(k, 'GAGAL', e, flush=True)
            try:
                pg.goto('https://pse.komdigi.go.id/pse', timeout=90000); time.sleep(4); pg.get_by_text('CARI PSE').first.click(); time.sleep(4)
            except Exception: pass
        json.dump(hasil, open(hp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    ctx.close()
print('SELESAI', sum(1 for v in hasil.values() if v.get('baris_cocok')), 'PT punya pendaftaran PSE dari', len(hasil), flush=True)
