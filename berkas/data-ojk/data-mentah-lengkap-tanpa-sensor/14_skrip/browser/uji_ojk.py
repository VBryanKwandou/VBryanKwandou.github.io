import sys,time; sys.stdout.reconfigure(encoding="utf-8")
from playwright.sync_api import sync_playwright
SP=sys.argv[1]
with sync_playwright() as p:
    ctx=p.chromium.launch_persistent_context(SP+'/browser/profil_chrome',channel='chrome',headless=False,locale='id-ID',viewport={'width':1300,'height':900})
    pg=ctx.new_page()
    pg.goto('https://ojk.go.id/id/kanal/iknb/data-dan-statistik/direktori/fintech/Default.aspx',timeout=90000)
    time.sleep(6)
    t=pg.inner_text('body'); print(t[:2700])
    links=pg.eval_on_selector_all('a','els=>els.map(e=>e.innerText.trim().slice(0,60)+" | "+e.href)')
    print('\n'.join(l for l in links if 'Pages' in l or 'Page' in l or 'next' in l.lower() or '>' in l[:3]))
    ctx.close()
