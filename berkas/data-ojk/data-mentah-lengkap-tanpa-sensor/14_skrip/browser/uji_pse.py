import sys,time; sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
SP=sys.argv[1]
with sync_playwright() as p:
    ctx=p.chromium.launch_persistent_context(SP+'/browser/profil_pse',channel='chrome',headless=False,locale='id-ID',viewport={'width':1300,'height':900})
    pg=ctx.new_page(); reqs=[]
    pg.on('response',lambda r: reqs.append((r.url,r.status)) if ('google' not in r.url and r.request.resource_type in ('xhr','fetch')) else None)
    pg.goto('https://pse.komdigi.go.id/pse',timeout=90000); time.sleep(4)
    pg.get_by_text('CARI PSE').first.click(); time.sleep(5)
    print(pg.url); print(pg.inner_text('body')[:1200])
    inp=pg.locator('input').all(); print('input',len(inp),[i.get_attribute('placeholder') for i in inp])
    if inp:
        inp[0].fill('Pasar Dana Pinjaman'); inp[0].press('Enter'); time.sleep(6)
        print(pg.inner_text('body')[:2500])
    for u,s in reqs[:40]: print(s,u[:200])
    ctx.close()
