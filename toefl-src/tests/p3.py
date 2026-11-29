import os as _os
WWW=_os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'..','..'))  # repo root: /toefl/ is the app
import threading, http.server, functools, time
from playwright.sync_api import sync_playwright
import os, re
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def send_head(self):
        rng=self.headers.get('Range'); path=self.translate_path(self.path)
        if not rng or not os.path.isfile(path): return super().send_head()
        m=re.match(r'bytes=(\d*)-(\d*)',rng); size=os.path.getsize(path)
        a=int(m[1]) if m[1] else 0; b=int(m[2]) if m[2] else size-1; b=min(b,size-1)
        f=open(path,'rb'); f.seek(a); self._left=b-a+1
        self.send_response(206); self.send_header('Content-Type',self.guess_type(path)); self.send_header('Accept-Ranges','bytes')
        self.send_header('Content-Range',f'bytes {a}-{b}/{size}'); self.send_header('Content-Length',str(b-a+1)); self.end_headers(); return f
    def copyfile(self, src, dst):
        n=getattr(self,'_left',None)
        if n is None: return super().copyfile(src,dst)
        while n>0:
            c=src.read(min(65536,n))
            if not c: break
            dst.write(c); n-=len(c)
        self._left=None
http.server.ThreadingHTTPServer.allow_reuse_address=True
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8779),functools.partial(Q,directory=WWW));threading.Thread(target=srv.serve_forever,daemon=True).start()
U='http://127.0.0.1:8779/toefl/'
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    ctx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
    pg=ctx.new_page(); pg.on('pageerror',lambda e:errs.append('PE '+str(e))); pg.on('console',lambda m: m.type=='error' and errs.append('CE '+m.text[:160]))
    pg.goto(U+'#practice'); pg.wait_for_timeout(1500); pg.screenshot(path='/tmp/l_practice.png')
    pg.click('a.lec.ban'); pg.wait_for_timeout(800); print('hash',pg.evaluate('location.hash')); pg.screenshot(path='/tmp/l_list.png',full_page=True)
    pg.click('a.lt[href="#lec-conv"]'); pg.wait_for_timeout(1500); pg.screenshot(path='/tmp/l_view.png')
    st=pg.evaluate("(()=>{const v=document.querySelector('#lv');return {rs:v.readyState,err:v.error&&v.error.code,dur:v.duration,can:v.canPlayType('video/mp4; codecs=\"avc1.64001F, mp4a.40.2\"'),w:v.getBoundingClientRect().width,h:v.getBoundingClientRect().height}})()")
    print('video',st)
    # simulate watched
    pg.evaluate("(()=>{const v=document.querySelector('#lv');v.muted=true;v.currentTime=v.duration*0.95;return v.play().catch(e=>String(e))})()"); pg.wait_for_timeout(2500); print('ct',pg.evaluate("[document.querySelector('#lv').currentTime,document.querySelector('#lv').paused,location.hash]"), errs); print('stored', pg.evaluate("localStorage.getItem('toefl26v2')"))
    pg.goto(U+'#type-conv'); pg.wait_for_timeout(600); pg.screenshot(path='/tmp/l_type_seen.png')
    pg.goto(U+'#type-cw'); pg.wait_for_timeout(600); pg.screenshot(path='/tmp/l_type.png')
    pg.goto(U+'#lectures'); pg.wait_for_timeout(600); print('sub',pg.inner_text('.appbar small'))
    pg.goto(U+'#lec-iv'); pg.wait_for_timeout(600); print('last next card', pg.locator('#app a.lec').count())
    pg.emulate_media(color_scheme='dark'); pg.goto(U+'#lectures'); pg.wait_for_timeout(600); pg.screenshot(path='/tmp/l_list_dark.png')
    print('errs',errs)
