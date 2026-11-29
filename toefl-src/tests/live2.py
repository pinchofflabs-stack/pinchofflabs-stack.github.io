from playwright.sync_api import sync_playwright
U='https://pinchofflabs-stack.github.io/toefl/'
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':390,'height':844})
    pg=ctx.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: m.type=='error' and errs.append(m.text[:150]))
    pg.goto(U+'#lectures'); pg.wait_for_timeout(2500); print('tiles',pg.locator('a.lt').count())
    for t in ['cw','bs','iv']:
        pg.goto(U+'#lec-'+t); pg.wait_for_timeout(3000)
        print(t, pg.evaluate("(()=>{const v=document.querySelector('#lv');return [v.readyState,v.error&&v.error.code,Math.round(v.duration)]})()"))
    pg.evaluate("document.querySelector('#lv').muted=true;document.querySelector('#lv').play()"); pg.wait_for_timeout(3000)
    print('playing at', pg.evaluate("document.querySelector('#lv').currentTime"))
    print('errs',errs)
