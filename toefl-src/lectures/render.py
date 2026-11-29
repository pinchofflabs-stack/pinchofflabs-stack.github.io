import os, re, sys, json, subprocess, math, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); APP = os.path.normpath(os.path.join(HERE, '..', '..', 'toefl'))
sys.path.insert(0, HERE)
from lectures import L

W, H = 720, 1280
FPS = 30
XF = 0.35  # crossfade between beats
AUDIO_DIR = os.path.join(APP, 'audio')
OUT = os.path.join(APP, 'lectures')  # finished .mp4 + poster .jpg go straight into the app
TMP = os.path.join(HERE, 'tmp')  # frames and scene files (git-ignored)
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)

REG = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
MED = '/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
BOLD = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
BLACK = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
_fc = {}
def F(path, size):
    k = (path, size)
    if k not in _fc: _fc[k] = ImageFont.truetype(path, size, index=1)
    return _fc[k]

C = dict(bg=(245, 246, 250), surf=(255, 255, 255), text=(15, 23, 42), muted=(75, 85, 101), line=(225, 230, 239),
         pri=(79, 70, 229), pri_soft=(236, 237, 255), ok=(21, 128, 61), ok_soft=(231, 246, 236), bad=(200, 30, 30), bad_soft=(253, 236, 236),
         hl=(254, 240, 138), cap=(15, 23, 42), surf2=(238, 241, 248))
SECC = {'R': (79, 70, 229), 'L': (14, 116, 144), 'W': (180, 83, 9), 'S': (190, 18, 60)}
SECK = {'R': '읽기', 'L': '듣기', 'W': '쓰기', 'S': '말하기'}

def tw(d, s, f): return d.textlength(s, font=f)

def wrap_plain(d, text, f, width):
    """Wrap Korean/English text by words, falling back to characters."""
    lines, cur = [], ''
    for word in text.split(' '):
        cand = (cur + ' ' + word).strip() if cur else word
        if tw(d, cand, f) <= width: cur = cand; continue
        if cur: lines.append(cur)
        if tw(d, word, f) <= width: cur = word
        else:
            cur = ''
            for ch in word:
                if tw(d, cur + ch, f) > width: lines.append(cur); cur = ch
                else: cur += ch
    if cur: lines.append(cur)
    return lines

TOK = re.compile(r'\{([hoxbum]):(.*?)\}')
def parse(s):
    out, i = [], 0
    for m in TOK.finditer(s):
        if m.start() > i: out.append((s[i:m.start()], 'n'))
        out.append((m.group(2), m.group(1))); i = m.end()
    if i < len(s): out.append((s[i:], 'n'))
    return out

def rich_layout(d, s, width, size=28):
    """Return list of lines; each line list of (x, word, style, font)."""
    segs = parse(s)
    words = []
    for txt, sty in segs:
        parts = re.split(r'(\s+)', txt)
        for p in parts:
            if p == '': continue
            words.append((p, sty))
    lines, cur, x = [], [], 0
    for w_, sty in words:
        f = F(BOLD if sty in ('b', 'o') else REG, size)
        if w_.isspace():
            if cur: x += tw(d, ' ', f)
            continue
        wd = tw(d, w_, f)
        if x + wd > width and cur:
            lines.append(cur); cur, x = [], 0
        cur.append((x, w_, sty, f)); x += wd
    if cur: lines.append(cur)
    return lines

def draw_rich(d, s, x0, y0, width, size=28, lh=None, dim=False):
    lh = lh or int(size * 1.55)
    lines = rich_layout(d, s, width, size)
    y = y0
    for ln in lines:
        for j, (x, w_, sty, f) in enumerate(ln):
            wd = tw(d, w_, f)
            # a highlight runs on through the space to the next highlighted word
            nxt = ln[j + 1] if j + 1 < len(ln) else None
            if sty == 'h':
                right = nxt[0] if nxt and nxt[2] == 'h' else x + wd + 3
                d.rectangle([x0 + x - 3, y + 4, x0 + right, y + lh - 6], fill=C['hl'] if not dim else (254, 248, 200))
            if sty == 'o': d.rounded_rectangle([x0 + x - 4, y + 2, x0 + x + wd + 4, y + lh - 4], 6, fill=C['ok_soft'])
            if sty == 'u': d.rounded_rectangle([x0 + x - 3, y + 2, x0 + x + wd + 3, y + lh - 4], 6, fill=C['pri_soft'])
        for (x, w_, sty, f) in ln:
            col = {'o': C['ok'], 'x': C['bad'], 'u': C['pri'], 'm': (148, 155, 170)}.get(sty, C['text'])
            if dim and sty in ('n', 'b', 'h'): col = (125, 133, 150)
            d.text((x0 + x, y + (lh - size) / 2 - size * 0.12), w_, font=f, fill=col)
            wd = tw(d, w_, f)
            if sty == 'x': d.line([x0 + x, y + lh / 2, x0 + x + wd, y + lh / 2], fill=C['bad'], width=3)
        y += lh
    return y

def rich_height(d, s, width, size=28, lh=None):
    lh = lh or int(size * 1.55)
    return len(rich_layout(d, s, width, size)) * lh

# ---------------------------------------------------------------- frame chrome
def base(lec, idx, prog):
    im = Image.new('RGB', (W, H), C['bg']); d = ImageDraw.Draw(im)
    sc = SECC[lec['sec']]
    d.rectangle([0, 0, W, 10], fill=sc)
    d.text((40, 38), f"TOEFL 2026 유형 강의 · {idx:02d}/12", font=F(MED, 22), fill=C['muted'])
    chip = SECK[lec['sec']]; cf = F(BOLD, 20); cw_ = tw(d, chip, cf) + 28
    d.rounded_rectangle([W - 40 - cw_, 34, W - 40, 68], 17, fill=sc)
    d.text((W - 40 - cw_ + 14, 37), chip, font=cf, fill=(255, 255, 255))
    d.text((40, 74), lec['ko'], font=F(BOLD, 34), fill=C['text'])
    d.text((40, 122), lec['en'], font=F(REG, 22), fill=C['muted'])
    d.line([40, 166, W - 40, 166], fill=C['line'], width=2)
    # progress
    d.rounded_rectangle([40, H - 30, W - 40, H - 22], 4, fill=C['line'])
    d.rounded_rectangle([40, H - 30, 40 + max(8, (W - 80) * prog), H - 22], 4, fill=sc)
    return im, d

def caption(d, text):
    x0, y0, x1, y1 = 32, 1018, W - 32, 1236
    d.rounded_rectangle([x0, y0, x1, y1], 22, fill=C['cap'])
    f = F(MED, 29); lines = wrap_plain(d, text, f, x1 - x0 - 56)
    lh = 44; total = len(lines) * lh; y = y0 + (y1 - y0 - total) / 2
    for ln in lines:
        d.text((x0 + 28, y), ln, font=f, fill=(255, 255, 255)); y += lh

def heading(d, h, y=196):
    d.text((40, y), h, font=F(BOLD, 38), fill=C['text'])
    return y + 70

def card(d, x0, y0, x1, y1, border=None, fill=None):
    d.rounded_rectangle([x0, y0, x1, y1], 20, fill=fill or C['surf'], outline=border or C['line'], width=3 if border else 2)

ICON_CHECK = lambda d, cx, cy, r, col: (d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col), d.line([cx - r * .45, cy, cx - r * .1, cy + r * .38, cx + r * .5, cy - r * .35], fill=(255, 255, 255), width=4, joint='curve'))
def ICON_X(d, cx, cy, r, col):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col); k = r * .4
    d.line([cx - k, cy - k, cx + k, cy + k], fill=(255, 255, 255), width=4); d.line([cx - k, cy + k, cx + k, cy - k], fill=(255, 255, 255), width=4)

# ---------------------------------------------------------------- scene drawers -> list of (img, caption, audio, extra)
def sc_title(lec, idx, s):
    out = []
    for cap in s['caps']:
        im = Image.new('RGB', (W, H), C['bg']); d = ImageDraw.Draw(im); sc = SECC[lec['sec']]
        d.rectangle([0, 0, W, 430], fill=sc)
        d.text((48, 70), "TOEFL iBT 2026", font=F(MED, 28), fill=(255, 255, 255))
        d.text((48, 108), "유형별 강의", font=F(BOLD, 28), fill=(255, 255, 255))
        d.text((48, 190), f"{idx:02d}", font=F(BLACK, 150), fill=(255, 255, 255))
        chip = SECK[lec['sec']] + ' 영역'; cf = F(BOLD, 24); cw_ = tw(d, chip, cf) + 32
        d.rounded_rectangle([48, 470, 48 + cw_, 514], 22, fill=C['surf'], outline=sc, width=3)
        d.text((64, 474), chip, font=cf, fill=sc)
        y = 540
        for ln in wrap_plain(d, lec['ko'], F(BLACK, 66), W - 96):
            d.text((48, y), ln, font=F(BLACK, 66), fill=C['text']); y += 84
        d.text((48, y + 6), lec['en'], font=F(MED, 30), fill=C['muted'])
        caption(d, cap); out.append((im, cap, None, 1.0))
    return out

def sc_facts(lec, idx, s, prog):
    out = []
    for cap in s['caps']:
        im, d = base(lec, idx, prog); y = heading(d, s['h'])
        for lab, val in s['rows']:
            f = F(BOLD, 30); lines = wrap_plain(d, val, f, W - 80 - 200 - 40)
            h = max(84, 30 + len(lines) * 44)
            card(d, 40, y, W - 40, y + h)
            d.text((64, y + h / 2 - 16), lab, font=F(MED, 24), fill=SECC[lec['sec']])
            yy = y + (h - len(lines) * 44) / 2 - 4
            for ln in lines: d.text((250, yy), ln, font=f, fill=C['text']); yy += 44
            y += h + 14
        caption(d, cap); out.append((im, cap, None, 1.5 if cap == s['caps'][0] else 0))
    return out

def sc_bullets(lec, idx, s, prog):
    out = []; sc = SECC[lec['sec']]; n = len(s['items'])
    for k, cap in enumerate(s['caps']):
        im, d = base(lec, idx, prog); y = heading(d, s['h'])
        gap = 14
        for i, it in enumerate(s['items'][:k + 1]):
            f = F(BOLD if i == k else MED, 31); lines = wrap_plain(d, it, f, W - 80 - 110)
            h = max(92, 36 + len(lines) * 44)
            cur = i == k
            card(d, 40, y, W - 40, y + h, border=sc if cur else None, fill=C['surf'] if cur else (250, 251, 253))
            cx, cy = 92, y + h / 2
            if s['kind'] == 'x': ICON_X(d, cx, cy, 22, C['bad'] if cur else (190, 196, 206))
            elif s['kind'] == 'quote':
                d.rounded_rectangle([cx - 22, cy - 22, cx + 22, cy + 22], 10, fill=sc if cur else (190, 196, 206)); d.text((cx - 9, cy - 24), '“', font=F(BLACK, 40), fill=(255, 255, 255))
            else:
                d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=sc if cur else (190, 196, 206))
                num = str(i + 1); nf = F(BOLD, 26); d.text((cx - tw(d, num, nf) / 2, cy - 19), num, font=nf, fill=(255, 255, 255))
            yy = y + (h - len(lines) * 44) / 2 - 4
            for ln in lines: d.text((134, yy), ln, font=f, fill=C['text'] if cur else C['muted']); yy += 44
            y += h + gap
        caption(d, cap); out.append((im, cap, None, 0.5))
    return out

def soft(col, a=0.12):
    return tuple(int(255 + (c - 255) * a) for c in col)

def player_pill(d, y, label, sc, draw=True):
    h = 116
    if draw:
        card(d, 40, y, W - 40, y + h, fill=C['surf2'])
        cy = y + h / 2
        d.ellipse([64, cy - 32, 128, cy + 32], fill=sc)
        d.polygon([(88, cy - 15), (88, cy + 15), (113, cy)], fill=(255, 255, 255))
        d.text((152, y + 16), label, font=F(BOLD, 28), fill=C['text'])
        import random; rnd = random.Random(label)
        for i in range(24):
            hh = 6 + rnd.random() * 18; x = 154 + i * 18; wc = y + 86
            d.rounded_rectangle([x, wc - hh / 2, x + 8, wc + hh / 2], 3, fill=sc)
    return y + h + 22

def ex_blocks(d, lec, s, b, y, size, draw, fade=0):
    sc = SECC[lec['sec']]
    lab = s.get('label', '예제'); lf = F(BOLD, 20); lw = tw(d, lab, lf) + 24
    if b.get('player'): y = player_pill(d, y, b['player'] + (' · 영어 음성' if b.get('audio') else ''), sc, draw)
    if b.get('text'):
        lh = int(size * 1.55)
        hh = sum(rich_height(d, t, W - 80 - 56, size, lh) + 10 for t in b['text']) + 52
        if draw:
            card(d, 40, y + 8, W - 40, y + 8 + hh)
            d.rounded_rectangle([60, y - 6, 60 + lw, y + 24], 15, fill=sc); d.text((72, y - 5), lab, font=lf, fill=(255, 255, 255))
            yy = y + 8 + 32
            for ti, t in enumerate(b['text']):
                yy = draw_rich(d, t, 68, yy, W - 80 - 56, size, lh, dim=ti < fade) + 10
        y += hh + 30
    if b.get('memo'):
        rows = b['memo']; ms = min(28, size); rh = int(ms * 2.05)
        hh = len(rows) * rh + 44
        if draw:
            card(d, 40, y + 8, W - 40, y + 8 + hh, fill=(255, 253, 240), border=(234, 220, 160))
            d.rounded_rectangle([60, y - 6, 60 + tw(d, '메모', lf) + 24, y + 24], 15, fill=(180, 140, 20)); d.text((72, y - 5), '메모', font=lf, fill=(255, 255, 255))
            yy = y + 8 + 26
            for k_, v_ in rows:
                d.text((66, yy + 6), k_, font=F(BOLD, ms - 3), fill=(150, 110, 10))
                for ln in wrap_plain(d, v_, F(MED, ms), W - 80 - 170)[:1]: d.text((178, yy + 3), ln, font=F(MED, ms), fill=C['text'])
                yy += rh
        y += hh + 30
    if b.get('q'):
        qs = min(30, size); qf = F(BOLD, qs); ql = wrap_plain(d, b['q'], qf, W - 80)
        for ln in ql:
            if draw: d.text((40, y), ln, font=qf, fill=C['text'])
            y += int(qs * 1.45)
        y += 10
    if b.get('opts'):
        letters = 'ABCD'; os_ = min(28, size - 2); olh = int(os_ * 1.4)
        for i, (t, stt) in enumerate(b['opts']):
            of = F(MED, os_); lines = wrap_plain(d, t, of, W - 80 - 130)
            h = max(66, 24 + len(lines) * olh)
            if draw:
                fill = C['ok_soft'] if stt == 'ok' else C['bad_soft'] if stt == 'bad' else C['surf']
                bord = C['ok'] if stt == 'ok' else C['bad'] if stt == 'bad' else None
                card(d, 40, y, W - 40, y + h, border=bord, fill=fill)
                kc = C['ok'] if stt == 'ok' else C['bad'] if stt == 'bad' else C['surf2']
                d.ellipse([58, y + h / 2 - 18, 94, y + h / 2 + 18], fill=kc)
                d.text((76 - tw(d, letters[i], F(BOLD, 20)) / 2, y + h / 2 - 15), letters[i], font=F(BOLD, 20), fill=(255, 255, 255) if stt else C['muted'])
                yy = y + (h - len(lines) * olh) / 2 - 3
                for ln in lines: d.text((110, yy), ln, font=of, fill=C['text']); yy += olh
                if stt == 'ok': ICON_CHECK(d, W - 74, y + h / 2, 17, C['ok'])
                if stt == 'bad': ICON_X(d, W - 74, y + h / 2, 17, C['bad'])
            y += h + 12
    return y

def sc_example(lec, idx, s, prog):
    out = []
    # one text size per scene so the text does not jump between beats
    probe = Image.new('RGB', (W, H)); pd = ImageDraw.Draw(probe)
    size = 24
    for cand in (34, 32, 30, 28, 26, 24):
        if all(ex_blocks(pd, lec, s, b, 266, cand, False) <= 1000 for b in s['beats']): size = cand; break
    prev = None
    for b in s['beats']:
        im, d = base(lec, idx, prog); y = heading(d, s['h'])
        t = b.get('text') or []
        fade = len(prev) if prev and len(t) > len(prev) and t[:len(prev)] == prev and len(prev) > 0 else 0
        ex_blocks(d, lec, s, b, y, size, True, fade)
        prev = t
        caption(d, b['cap']); out.append((im, b['cap'], b.get('audio'), b.get('extra', 0)))
    return out

def sc_chips(lec, idx, s, prog):
    out = []; sc = SECC[lec['sec']]
    for picked, cap in s['beats']:
        im, d = base(lec, idx, prog); y = heading(d, s['h'])
        # speech bubble
        f = F(BOLD, 30); bw = min(W - 80, tw(d, '“' + s['ctx'] + '”', f) + 48)
        lines = wrap_plain(d, '“' + s['ctx'] + '”', f, W - 80 - 48); bh = 30 + len(lines) * 46
        card(d, 40, y, 40 + bw if len(lines) == 1 else W - 40, y + bh, fill=C['surf2'])
        yy = y + 14
        for ln in lines: d.text((64, yy), ln, font=f, fill=C['text']); yy += 46
        y += bh + 30
        def chips_row(ws, y, style):
            x = 56; f2 = F(BOLD, 28); rows_y = y
            for w_ in ws:
                cw_ = tw(d, w_, f2) + 36
                if x + cw_ > W - 56: x = 56; rows_y += 72
                fill = C['ok_soft'] if style == 'done' else soft(sc, .14) if style == 'ans' else C['surf']
                bord = C['ok'] if style == 'done' else sc if style == 'ans' else C['line']
                d.rounded_rectangle([x, rows_y, x + cw_, rows_y + 58], 14, fill=fill, outline=bord, width=3)
                d.text((x + 18, rows_y + 8), w_, font=f2, fill=C['text']); x += cw_ + 12
            return rows_y + 58
        done = len(picked) == len(s['words'])
        d.text((40, y), '내가 만든 문장', font=F(MED, 22), fill=C['muted']); y += 36
        d.rounded_rectangle([40, y, W - 40, y + 180], 18, outline=sc if not done else C['ok'], width=3, fill=soft(sc, .07) if not done else C['ok_soft'])
        if picked: chips_row(picked, y + 20, 'done' if done else 'ans')
        else: d.text((64, y + 70), '여기에 문장이 만들어져요', font=F(REG, 24), fill=C['muted'])
        y += 210
        rest = list(s['words'])
        for p in picked: rest.remove(p)
        d.text((40, y), '남은 단어', font=F(MED, 22), fill=C['muted']); y += 36
        d.rounded_rectangle([40, y, W - 40, y + 180], 18, outline=C['line'], width=3)
        if rest: chips_row(rest, y + 20, 'pool')
        caption(d, cap); out.append((im, cap, None, 1.0))
    return out

def sc_end(lec, idx, s, prog):
    out = []; sc = SECC[lec['sec']]
    for cap in s['caps']:
        im, d = base(lec, idx, prog); y = heading(d, '오늘의 핵심')
        for it in s['items']:
            card(d, 40, y, W - 40, y + 96)
            ICON_CHECK(d, 92, y + 48, 24, C['ok'])
            d.text((134, y + 24), it, font=F(BOLD, 31), fill=C['text']); y += 110
        y += 20
        card(d, 40, y, W - 40, y + 150, fill=soft(sc, .1), border=sc)
        d.text((68, y + 26), '앱에서 바로 연습하기', font=F(BOLD, 30), fill=sc)
        d.text((68, y + 80), f"연습 탭 → {lec['ko']}", font=F(MED, 28), fill=C['text'])
        caption(d, cap); out.append((im, cap, None, 0.8))
    return out

# ---------------------------------------------------------------- audio + encoding
def clip_pcm(name):
    wav = f'{TMP}/{name}.wav'
    if not os.path.exists(wav):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{AUDIO_DIR}/{name}.mp3', '-ac', '1', '-ar', '44100', wav], check=True)
    import soundfile as sf
    a, sr = sf.read(wav, dtype='float32'); return a

def read_time(cap): return max(3.6, 1.4 + len(cap.replace(' ', '')) / 7.0)

def encode_scene(beats, path):
    """beats: list of (png_path, dur, audio_name_or_None). One file per scene with in-file crossfades and its own audio."""
    n = len(beats)
    args = ['ffmpeg', '-y', '-loglevel', 'error']
    for png, dur, _ in beats: args += ['-framerate', str(FPS), '-i', png]
    fl = []
    for i, (png, dur, _) in enumerate(beats):
        fl.append(f'[{i}:v]format=yuv420p,loop=-1:1:0,trim=duration={dur:.3f},setpts=PTS-STARTPTS,fps={FPS}[v{i}]')
    last = 'v0'; acc = beats[0][1]; starts = [0.0]
    for i in range(1, n):
        off = acc - XF; starts.append(off)
        fl.append(f'[{last}][v{i}]xfade=transition=fade:duration={XF}:offset={off:.3f}[x{i}]'); last = f'x{i}'; acc = off + beats[i][1]
    total = acc
    # audio
    a = np.zeros(int(total * 44100) + 4410, dtype=np.float32)
    for (png, dur, au), stt in zip(beats, starts):
        if au:
            c = clip_pcm(au) * 0.95; o = int((stt + 0.45) * 44100)
            a[o:o + len(c)] += c[:max(0, len(a) - o)]
    import soundfile as sf
    awav = path + '.wav'; sf.write(awav, a, 44100)
    args += ['-i', awav, '-filter_complex', ';'.join(fl), '-map', f'[{last}]', '-map', f'{n}:a',
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-tune', 'stillimage', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-g', str(FPS * 4),
             '-c:a', 'aac', '-b:a', '96k', '-ar', '44100', '-ac', '1', '-t', f'{total:.3f}', path + '.part.mp4']
    subprocess.run(args, check=True); os.replace(path + '.part.mp4', path); os.remove(awav)
    return total

def clip_len(name): return len(clip_pcm(name)) / 44100

def build(lec, idx, only_frames=False):
    d = f'{TMP}/{lec["id"]}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    # first pass: count beats to get progress
    scenes = lec['scenes']
    drawn = []
    total_beats = sum(len(s.get('caps') or s.get('beats') or []) for s in scenes); k = 0
    for si, s in enumerate(scenes):
        prog = k / total_beats
        t = s['t']
        if t == 'title': r = sc_title(lec, idx, s)
        elif t == 'facts': r = sc_facts(lec, idx, s, prog)
        elif t == 'bullets': r = sc_bullets(lec, idx, s, prog)
        elif t == 'example': r = sc_example(lec, idx, s, prog)
        elif t == 'chips': r = sc_chips(lec, idx, s, prog)
        elif t == 'end': r = sc_end(lec, idx, s, prog)
        k += len(r)
        drawn.append(r)
    pngs = []
    for si, r in enumerate(drawn):
        sc_beats = []
        for bi, (im, cap, au, extra) in enumerate(r):
            p = f'{d}/s{si:02d}_b{bi:02d}.png'; im.save(p); pngs.append(p)
            dur = read_time(cap) + extra
            if au: dur = max(dur, clip_len(au) + 1.6)
            sc_beats.append((p, dur + XF, au))
        if not only_frames: drawn[si] = sc_beats
    if only_frames: return pngs
    files = []; total = 0
    for si, sc_beats in enumerate(drawn):
        p = f'{d}/scene{si:02d}.mp4'; total += encode_scene(sc_beats, p); files.append(p)
    lst = f'{d}/list.txt'; open(lst, 'w').write(''.join(f"file '{f}'\n" for f in files))
    out = f'{OUT}/{lec["id"]}.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', out + '.part.mp4'], check=True)
    os.replace(out + '.part.mp4', out)
    # poster
    Image.open(f'{d}/s00_b00.png').convert('RGB').save(f'{OUT}/{lec["id"]}.jpg', quality=85)
    return out, total

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    ids = sys.argv[2].split(',') if len(sys.argv) > 2 else [l['id'] for l in L]
    meta = []
    for i, lec in enumerate(L, 1):
        if lec['id'] not in ids: continue
        if mode == 'frames': print(lec['id'], len(build(lec, i, True)))
        else:
            out, total = build(lec, i); print(lec['id'], round(total, 1), 's', os.path.getsize(out) // 1024, 'KB', flush=True)
            meta.append({'id': lec['id'], 'dur': round(total)})
    if mode != 'frames':
        old = {}
        if os.path.exists(f'{HERE}/lectures.json'): old = {m['id']: m for m in json.load(open(f'{HERE}/lectures.json'))}
        for m in meta: old[m['id']] = m
        json.dump([old[l['id']] for l in L if l['id'] in old], open(f'{HERE}/lectures.json', 'w'))
        print('index.html: const LEC={' + ','.join(f"{m['id']}:{m['dur']}" for m in json.load(open(f'{HERE}/lectures.json'))) + '};')
