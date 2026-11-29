import os as _os
WWW=_os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'..','..'))  # repo root: /toefl/ is the app
from playwright.sync_api import sync_playwright
import time
U='https://pinchofflabs-stack.github.io/toefl/'
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':390,'height':844}); pg=ctx.new_page()
    pg.on('pageerror',lambda e:errs.append('PE '+str(e))); pg.on('console',lambda m: m.type=='error' and errs.append('CE '+m.text[:150]))
    pg.goto(U); pg.wait_for_timeout(2500); print('title:',pg.inner_text('#appbar')[:40].replace('\n',' '),'| sw:',pg.evaluate("navigator.serviceWorker.getRegistration().then(r=>!!r)"))
    pg.screenshot(path='/tmp/live_home.png')
    pg.goto(U+'#item-lr-pr1'); pg.wait_for_timeout(1500)
    t0=time.time(); pg.locator('.card[data-i="0"] input[type=file]').set_input_files(_os.path.join(WWW,'toefl','audio','pr1_0.mp3'))
    pg.wait_for_function("document.querySelector('.card[data-i=\"0\"] .said').textContent.length>0",timeout=240000)
    print('live recognition:',pg.inner_text('.card[data-i="0"] .said')[:80],round(time.time()-t0,1),'s')
    b.close()
print('ERR',errs)
