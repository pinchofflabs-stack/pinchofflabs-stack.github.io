import os as _os
WWW=_os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'..','..'))  # repo root: /toefl/ is the app
import threading, http.server, functools, json, time
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
http.server.ThreadingHTTPServer.allow_reuse_address=True
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8777),functools.partial(Q,directory=WWW));threading.Thread(target=srv.serve_forever,daemon=True).start()
U='http://127.0.0.1:8777/toefl/'
FB={"band":4.5,"summary_ko":"좋아요","strengths_ko":["구조"],"fixes":[{"original":"good idea","better":"great idea","why_ko":"자연스러움"}],"tips_ko":["예시"],"model_answer":"Model."}
calls=[]
def openai_chat(route):
    body=json.loads(route.request.post_data or '{}'); calls.append(('chat',body.get('model'),'json' if body.get('response_format') else 'text'))
    prompt=body['messages'][-1]['content']
    if 'Write ONE new' in prompt: content=json.dumps({"title":"Gym notice","text":"The gym closes early Friday.","lvl":"m","qs":[{"q":"When?","opts":["Friday","Monday","Sunday","Never"],"a":0,"why":"금요일"}]})
    elif body.get('response_format'): content=json.dumps(FB)
    else: content='OK 튜터 답변'
    route.fulfill(status=200,content_type='application/json',body=json.dumps({"choices":[{"message":{"content":content}}]}),headers={'access-control-allow-origin':'*'})
def openai_stt(route):
    calls.append(('stt',)); route.fulfill(status=200,content_type='application/json',body=json.dumps({"text":"Welcome to Maple Hall."}),headers={'access-control-allow-origin':'*'})
def anth(route):
    body=json.loads(route.request.post_data or '{}'); calls.append(('anth',body.get('model'),route.request.headers.get('anthropic-dangerous-direct-browser-access')))
    route.fulfill(status=200,content_type='application/json',body=json.dumps({"content":[{"type":"text","text":json.dumps(FB)}]}),headers={'access-control-allow-origin':'*'})
def preflight(route):
    if route.request.method=='OPTIONS': route.fulfill(status=204,headers={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'POST'}); return True
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream'])
    ctx=b.new_context(viewport={'width':390,'height':844},permissions=['microphone'])
    ctx.route('https://api.openai.com/v1/chat/completions',lambda r: preflight(r) or openai_chat(r))
    ctx.route('https://api.openai.com/v1/audio/transcriptions',lambda r: preflight(r) or openai_stt(r))
    ctx.route('https://api.anthropic.com/v1/messages',lambda r: preflight(r) or anth(r))
    pg=ctx.new_page(); pg.on('pageerror',lambda e:errs.append('PE '+str(e))); pg.on('console',lambda m: m.type=='error' and errs.append('CE '+m.text[:160]))
    pg.goto(U); pg.wait_for_timeout(1500); pg.screenshot(path='/tmp/p_home.png')
    print('sw:',pg.evaluate("navigator.serviceWorker.controller?'controlled':'not yet'"), pg.evaluate("navigator.serviceWorker.getRegistration().then(r=>!!r)"))
    # settings
    pg.goto(U+'#records'); pg.wait_for_timeout(500); pg.fill('#ck','sk-test'); pg.click('#cTest'); pg.wait_for_timeout(600); print('test:',pg.inner_text('#cMsg')); pg.click('#cSave'); pg.wait_for_timeout(200)
    pg.screenshot(path='/tmp/p_settings.png',full_page=True)
    # grading
    pg.goto(U+'#type-em'); pg.wait_for_timeout(400); pg.locator('.list a.li').first.click(); pg.wait_for_timeout(300); pg.fill('#ta','Dear team, I cannot attend.'); pg.click('#fb'); pg.wait_for_timeout(800); print('band', pg.locator('.fb .band').inner_text())
    # gen
    pg.goto(U+'#type-dl'); pg.wait_for_timeout(400); pg.click('#gen'); pg.wait_for_timeout(800); print('gen ->',pg.evaluate('location.hash'))
    # tutor
    pg.goto(U+'#tutor'); pg.wait_for_timeout(400); pg.locator('#sug [data-s]').first.click(); pg.wait_for_timeout(600); print('tutor:',pg.locator('.msg').all_inner_texts()[-1])
    # recording with fake mic -> cloud stt
    pg.goto(U+'#type-lr'); pg.wait_for_timeout(400); pg.locator('.list a.li').first.click(); pg.wait_for_timeout(500)
    c=pg.locator('.card[data-i="0"]'); c.locator('.rbtn').click(); pg.wait_for_timeout(2500); print('rec state:',c.locator('.rec-st').inner_text()); pg.screenshot(path='/tmp/p_rec.png')
    c.locator('.rbtn').click(); pg.wait_for_function("document.querySelector('.card[data-i=\"0\"] input.input').value.length>0",timeout=60000)
    print('rec text:',c.locator('input.input').input_value(),'| said:',c.locator('.said').inner_text()[:60])
    # anthropic
    pg.goto(U+'#records'); pg.wait_for_timeout(400); pg.select_option('#cp','anthropic'); pg.fill('#ck','sk-ant-test'); pg.click('#cSave'); pg.wait_for_timeout(200)
    pg.goto(U+'#type-ad'); pg.wait_for_timeout(400); pg.locator('.list a.li').first.click(); pg.wait_for_timeout(300); pg.fill('#ta','I think parks are better.'); pg.click('#fb'); pg.wait_for_timeout(800); print('anth band', pg.locator('.fb .band').inner_text())
    # play some audio to cache, then offline reload
    pg.goto(U+'#item-lcr-pl1'); pg.wait_for_timeout(600); pg.click('.pb'); pg.wait_for_timeout(3500)
    print('caches:',pg.evaluate("caches.keys()"))
    ctx.set_offline(True); pg.reload(); pg.wait_for_timeout(1500); print('offline title:',pg.inner_text('#appbar')[:30]); pg.click('.pb'); pg.wait_for_timeout(1500); print('offline audio:',pg.inner_text('.player .st'))
    pg.screenshot(path='/tmp/p_offline.png'); ctx.set_offline(False)
    b.close()
print('calls',calls); print('ERR',errs)
