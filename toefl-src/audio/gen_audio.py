import os as _os
HERE=_os.path.dirname(_os.path.abspath(__file__)); APP=_os.path.normpath(_os.path.join(HERE,'..','..','toefl'))
import json, subprocess, numpy as np, soundfile as sf, os
from kokoro_onnx import Kokoro
K = Kokoro(_os.path.join(HERE,'tts','kokoro.onnx'), _os.path.join(HERE,'tts','voices.bin'))
B = json.load(open(_os.path.join(APP,'bank.json')))
OUT = _os.path.join(APP,'audio')
SR = 24000
def tts(text, voice, speed=1.0):
    s, sr = K.create(text, voice=voice, speed=speed, lang='en-us')
    return s
def save(name, chunks):
    gap = np.zeros(int(SR * 0.45), dtype=np.float32)
    parts = []
    for c in chunks:
        parts += [c, gap]
    a = np.concatenate([np.zeros(int(SR*0.2),dtype=np.float32)] + parts)
    wav = f'/tmp/{name}.wav'
    sf.write(wav, a, SR)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',wav,'-af','loudnorm=I=-17:TP=-1.5:LRA=11','-ar','24000','-ac','1','-b:a','48k',f'{OUT}/{name}.mp3'],check=True)
    os.remove(wav)
VO = {'S':'af_bella','A':'am_michael','L':'af_sarah','N':'am_eric','M':'am_liam','W':'af_nova','T':'am_puck','R':'am_liam','C':'am_michael'}
done = 0
for i, it in enumerate(B['lcr']):
    if os.path.exists(f"{OUT}/{it['id']}.mp3"): continue
    save(it['id'], [tts(it['say'], 'af_sarah' if i % 2 else 'am_michael')]); done += 1
for j, it in enumerate(B['lc']):
    if os.path.exists(f"{OUT}/{it['id']}.mp3"): continue
    pv = 'af_nicole' if j % 2 else 'am_adam'
    save(it['id'], [tts(l['text'], VO.get(l['who'], pv) if l['who'] != 'P' else pv, 0.97) for l in it['lines']]); done += 1
for it in B['lr']:
    for k, s in enumerate(it['sents']):
        n = f"{it['id']}_{k}"
        if os.path.exists(f"{OUT}/{n}.mp3"): continue
        save(n, [tts(s, 'af_heart', 0.95)]); done += 1
for it in B['iv']:
    for k, s in enumerate(it['qs']):
        n = f"{it['id']}_{k}"
        if os.path.exists(f"{OUT}/{n}.mp3"): continue
        save(n, [tts(s, 'am_echo')]); done += 1
for v in B['vocab']:
    n='v_'+v['w']
    if os.path.exists(f"{OUT}/{n}.mp3"): continue
    save(n,[tts(v['w'],'af_heart',0.9),tts(v['ex'],'af_heart',0.95)]); done += 1
print('generated', done)
