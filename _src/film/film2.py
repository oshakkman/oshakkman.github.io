"""OOS film v2: straight to the point, in the look of the OOS social campaign (flat gold, soft and ink
fields, heavy headlines, stamps and tickets). About 25 s, cut to music2.py (124 BPM).
Run:  python3 _src/film/film2.py en|ar  wide|tall
      wide = 1920x1080 (computers), tall = 1080x1920 (phones)
Story: who we are (first 2 s), the numbers, the reason, the excuses (no translation),
why this help is out of reach, what we do about it, the three offerings, the end card.
Figures: JEDCO (Jordan Enterprise Development Corporation): micro and small firms are about 98% of
businesses in Jordan and about half of private-sector jobs. No failure rate is stated, because no
reliable Jordan figure was found.
Needs: Pillow with raqm, numpy, ffmpeg; fonts Unbounded, Alexandria, Readex Pro in ~/.fonts."""
import os, sys, math, subprocess
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont

LANG = sys.argv[1] if len(sys.argv) > 1 else 'en'
SHAPE = sys.argv[2] if len(sys.argv) > 2 else 'wide'
AR = LANG == 'ar'
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
W, H = (1920, 1080) if SHAPE == 'wide' else (1080, 1920)
OUT = os.path.join(ROOT, 'assets', 'film', f'oos-film-{LANG}{"" if SHAPE == "wide" else "-tall"}.mp4')
TMP = os.environ.get('FILM_TMP', '/tmp/oosfilm') + f'/{LANG}-{SHAPE}'
FPS, T = 30, 25.5
BPM = 124
B = 60 / BPM
U = min(W, H) / 1080
TALL = H > W
M = int((0.09 if TALL else 0.085) * W)          # side margin
MAXW = W - 2 * M
FD = os.path.expanduser('~/.fonts/')
INK, SOFT, GOLD, WHITE = (17, 18, 20), (244, 242, 237), (226, 168, 17), (255, 255, 255)

_fc = {}


def F(size, fam='Unbounded', w=800):
    k = (int(size), fam, w)
    if k not in _fc:
        f = ImageFont.truetype(FD + fam + '.ttf', int(size), layout_engine=ImageFont.Layout.RAQM)
        try:
            f.set_variation_by_axes([w] if fam != 'ReadexPro' else [w, 0])
        except Exception:
            pass
        _fc[k] = f
    return _fc[k]


def isar(s):
    return any('\u0600' <= ch <= '\u06ff' for ch in s)


def HEAD(size):
    return F(size, 'Alexandria', 800) if AR else F(size, 'Unbounded', 800)


def BODY(size, w=500):
    return F(size, 'Alexandria', 600 if w > 500 else 500) if AR else F(size, 'ReadexPro', w)


_d0 = ImageDraw.Draw(Image.new('L', (1, 1)))


def tw(s, f):
    return _d0.textlength(s, font=f, direction='rtl', language='ar') if isar(s) else _d0.textlength(s, font=f)


def wrap(s, f, maxw):
    words, lines, cur = s.split(' '), [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if tw(t, f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur:
        lines.append(cur)
    return lines


_lc = {}


def block(key, s, f, fill, maxw=None, lh=1.08, stroke=0):
    """A wrapped text block on a transparent layer, aligned to the reading side."""
    k = (key, s, fill, maxw, stroke)
    if k in _lc:
        return _lc[k]
    lines = wrap(s, f, maxw or MAXW)
    asc, desc = f.getmetrics()
    step = int((asc + desc) * lh * (1.12 if AR else 1))
    wmax = int(max(tw(l, f) for l in lines)) + 8
    wmax += stroke * 2
    im = Image.new('RGBA', (wmax, step * (len(lines) - 1) + asc + desc + 8 + stroke * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        x = wmax - 4 - stroke - tw(l, f) if isar(l) else 4 + stroke
        kw = dict(direction='rtl', language='ar') if isar(l) else {}
        if stroke:
            kw.update(stroke_width=stroke, stroke_fill=INK + (255,))
        d.text((x, i * step + stroke), l, font=f, fill=fill + (255,), **kw)
    _lc[k] = im
    return im


def ease(x):
    x = min(1, max(0, x)); return 1 - (1 - x) ** 3


def back(x):  # small overshoot, for slams
    x = min(1, max(0, x)); c = 1.6
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def paste(fr, im, x, y, a=1.0, sc=1.0, rot=0.0, anchor='start'):
    if a <= .01:
        return
    if sc != 1.0:
        im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC)
    if rot:
        im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if a < .999:
        im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
    if anchor == 'center':
        x -= im.width // 2
    elif (anchor == 'start' and AR) or anchor == 'end':
        x -= im.width
    fr.alpha_composite(im, (int(x), int(y)))


SX = W - M if AR else M   # x where text starts on the reading side


def enter(fr, im, t, t0, y, dur=.24, anchor='start', x=None, slam=False):
    """Text arrives: rises 34 px and fades in (or slams in with a small overshoot)."""
    if t < t0:
        return
    p = (t - t0) / dur
    if slam:
        sc = 1.18 - .18 * back(p)
        paste(fr, im, SX if x is None else x, y, a=ease(p * 1.6), sc=sc, anchor=anchor)
    else:
        paste(fr, im, SX if x is None else x, y + 34 * U * (1 - ease(p)), a=ease(p), anchor=anchor)


# ---------------- copy ----------------
C = {
 'en': dict(
   k=['Who we are', 'The number', 'The number', 'The gap', 'The reason', 'The excuse', 'The gap', 'The fix', 'The fix', 'What we do', ''],
   who='A systems studio in Amman.',
   n1='98%', n1s='of businesses in Jordan are micro or small.',
   n2='About half', n2s='of private-sector jobs are in them.',
   src='Source: JEDCO',
   gap='Many don’t make it past their first five years.',
   r1='Not for lack of effort.', r2='For lack of systems.',
   ex=['بتهون.', 'خلص، ما عليك.', 'مشّيها هالمرة.'],
   g1='Risk. Governance. Systems.', g2='Usually built for banks and big corporations.', g3='Out of reach for most small businesses.',
   fix='We make it reachable.',
   h1='Not as heroes.', h2='We keep what matters, and keep it simple.',
   off=['Risk management & operational excellence', 'Digital clarity: enablement & transformation', 'Workflow, governance & systems setup'],
   name='Order of Systems.', stamp='ترتيب الأنظمة'),
 'ar': dict(
   k=['مين إحنا', 'الرقم', 'الرقم', 'الفجوة', 'السبب', 'العذر', 'الفجوة', 'الحل', 'الحل', 'شو منعمل', ''],
   who='استوديو أنظمة بعمّان.',
   n1='98%', n1s='من البزنسات بالأردن صغيرة أو متناهية الصغر.',
   n2='تقريباً النص', n2s='من وظائف القطاع الخاص عندهم.',
   src='المصدر: JEDCO',
   gap='وكثير منها ما بيكمّل أول خمس سنين.',
   r1='مش من قلّة تعب.', r2='من قلّة أنظمة.',
   ex=['بتهون.', 'خلص، ما عليك.', 'مشّيها هالمرة.'],
   g1='مخاطر. حوكمة. أنظمة.', g2='عادةً معمولة للبنوك والشركات الكبيرة.', g3='وبعيدة عن أغلب البزنسات الصغيرة.',
   fix='إحنا منقرّبها إلكم.',
   h1='مش لأنّا أبطال.', h2='بنمسك المهم، ومنخلّيه بسيط.',
   off=['إدارة المخاطر والتميّز التشغيلي', 'وضوح رقمي: تمكين وتحوّل', 'سير العمل والحوكمة وإعداد الأنظمة'],
   name='ترتيب الأنظمة.', stamp='ترتيب الأنظمة'),
}[LANG]

# scenes: (start beat, background, kicker index, traffic lights lit)
SC = [(0, INK, 0, 1), (4, GOLD, 1, 1), (8, SOFT, 2, 1), (12, INK, 3, 1), (16, GOLD, 4, 1),
      (20, INK, 5, 2), (26, SOFT, 6, 2), (32, GOLD, 7, 3), (36, INK, 8, 3), (40, SOFT, 9, 3), (46, INK, 10, 3)]
END_BEAT = 46
LOGO_W = Image.open(os.path.join(ROOT, 'logo-white.png')).convert('RGBA')
LOGO_B = Image.open(os.path.join(ROOT, 'logo-black.png')).convert('RGBA')


def logo(dark_bg, h):
    src = LOGO_W if dark_bg else LOGO_B
    return src.resize((int(src.width * h / src.height), int(h)), Image.LANCZOS)


_logos = {}


def LG(dark, h):
    k = (dark, int(h))
    if k not in _logos:
        _logos[k] = logo(dark, h)
    return _logos[k]


def fg_for(bg):
    return WHITE if bg == INK else INK


def chrome(fr, d, bg, kick, lit):
    fg = fg_for(bg)
    acc = INK if bg == GOLD else GOLD
    top = int(64 * U)
    if kick:
        f = BODY(26 * U, 600)
        lab = kick if AR else kick.upper()
        im = block('k', lab, f, fg)
        sq = int(14 * U)
        if AR:
            d.rectangle([W - M - sq, top + 10 * U, W - M, top + 10 * U + sq], fill=acc)
            paste(fr, im, W - M - sq - 14 * U, top - 2 * U, anchor='end')
        else:
            d.rectangle([M, top + 10 * U, M + sq, top + 10 * U + sq], fill=acc)
            paste(fr, im, M + sq + 14 * U, top - 2 * U, anchor='start')
    # traffic light: three lamps, lit as the story moves on
    r = int(11 * U); gap = int(34 * U)
    x0 = M + r if AR else W - M - r - 2 * gap
    for i in range(3):
        cx = x0 + i * gap; cy = top + 17 * U
        on = i < lit
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=acc if on else None, outline=fg if not on else acc, width=max(2, int(2.5 * U)))
    # small logo at the bottom, like the posts
    lg = LG(bg == INK, 34 * U)
    paste(fr, lg, SX, H - int(64 * U) - lg.height, anchor='start')


def ticket(text, scale=1.0):
    f = F(52 * U * scale, 'Unbounded', 800)
    tx = tw(text, f)
    pad = int(40 * U * scale)
    w, h = int(tx + pad * 2), int(f.getmetrics()[0] + f.getmetrics()[1] + pad * .9)
    im = Image.new('RGBA', (w + 16, h + 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([12, 12, w + 12, h + 12], fill=INK + (255,))           # offset shadow, like the posts
    d.rectangle([0, 0, w, h], fill=GOLD + (255,))
    hr = int(11 * U * scale)
    for x in (0, w):
        d.ellipse([x - hr, h // 2 - hr, x + hr, h // 2 + hr], fill=(0, 0, 0, 0))
    d.text((pad, pad * .38), text, font=f, fill=INK + (255,))
    return im


_tk = {}


def TK(text, s=1.0):
    if (text, s) not in _tk:
        _tk[(text, s)] = ticket(text, s)
    return _tk[(text, s)]


def stamp(s, fg):
    f = F(46 * U, 'Alexandria', 800)
    f2 = BODY(15 * U, 600)
    tx = tw(s, f); pad = int(22 * U)
    w = int(tx + pad * 2); h = int(f.getmetrics()[0] + f.getmetrics()[1] + 34 * U)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w - 1, h - 1], outline=fg + (255,), width=max(3, int(4 * U)))
    d.rectangle([7 * U, 7 * U, w - 1 - 7 * U, h - 1 - 7 * U], outline=fg + (255,), width=max(1, int(1.5 * U)))
    d.text((pad, 4 * U), s, font=f, fill=fg + (255,), direction='rtl', language='ar')
    sub = 'ORDER OF SYSTEMS'
    d.text(((w - tw(sub, f2)) / 2, h - 30 * U), sub, font=f2, fill=fg + (255,))
    return im


_st = {}


def ST(s, fg):
    if (s, fg) not in _st:
        _st[(s, fg)] = stamp(s, fg)
    return _st[(s, fg)]


def b(n):
    return n * B


def frame(fi):
    t = fi / FPS
    beat = t / B
    si = max(i for i, s in enumerate(SC) if s[0] <= beat)
    s0, bg, ki, lit = SC[si]
    fg = fg_for(bg)
    fr = Image.new('RGBA', (W, H), bg + (255,))
    d = ImageDraw.Draw(fr)
    chrome(fr, d, bg, C['k'][ki], lit)
    hs = (118 if not TALL else 132) * U
    mid = H * (.5 if not TALL else .47)

    if si == 0:   # who we are
        lg = LG(True, 150 * U)
        hb = block('who', C['who'], HEAD(hs * .62), WHITE)
        y0 = mid - (lg.height + 40 * U + hb.height + 60 * U + 110 * U) / 2
        enter(fr, lg, t, 0, y0, slam=True)
        enter(fr, hb, t, b(.6), y0 + lg.height + 40 * U)
        tk = TK('engineering change.')
        if t >= b(1.6):
            p = ease((t - b(1.6)) / .25)
            paste(fr, tk, SX, y0 + lg.height + 40 * U + hb.height + 60 * U, a=p, rot=2.5 * p, anchor='start')
        if t >= b(2.4):
            p = back((t - b(2.4)) / .25)
            st_ = ST(C['stamp'], WHITE)
            sx = (M + st_.width * .6) if AR else (W - M - st_.width * .6)
            paste(fr, st_, sx, (H - 190 * U - st_.height) if TALL else y0, a=min(1, p), sc=1.3 - .3 * p, rot=-6, anchor='center')
    elif si == 1:   # 98%
        ns = hs * 2.4
        while tw(C['n1'], F(ns, 'Unbounded', 800)) > MAXW * .92:
            ns -= 6
        nb = block('n1', C['n1'], F(ns, 'Unbounded', 800), INK)
        sb = block('n1s', C['n1s'], HEAD(hs * .5), INK, maxw=MAXW * (.9 if TALL else .7))
        y0 = mid - (nb.height + sb.height + 30 * U) / 2
        enter(fr, nb, t, b(4), y0, slam=True, x=SX)
        enter(fr, sb, t, b(5), y0 + nb.height + 30 * U)
        enter(fr, block('src', C['src'], BODY(24 * U, 500), INK), t, b(5.6), H - int(64 * U) - 34 * U - 70 * U)
    elif si == 2:   # about half of jobs
        nb = block('n2', C['n2'], HEAD(hs * 1.05), INK)
        sb = block('n2s', C['n2s'], HEAD(hs * .5), INK, maxw=MAXW * (.9 if TALL else .7))
        bw = MAXW * (1 if TALL else .62); n = 10; gap = 12 * U; cw = (bw - gap * (n - 1)) / n; ch = 90 * U * (1.4 if TALL else 1)
        y0 = mid - (nb.height + 24 * U + sb.height + 60 * U + ch) / 2
        enter(fr, nb, t, b(8), y0, slam=True)
        enter(fr, sb, t, b(9), y0 + nb.height + 24 * U)
        yb = y0 + nb.height + 24 * U + sb.height + 60 * U
        for i in range(n):
            x = (W - M - (i + 1) * cw - i * gap) if AR else (M + i * (cw + gap))
            on = i < 5
            p = ease((t - b(9.4) - i * .05) / .2)
            if p <= 0:
                continue
            col = INK if on else (205, 201, 192)
            hh = ch * p
            d.rectangle([x, yb + ch - hh, x + cw, yb + ch], fill=col)
        enter(fr, block('src', C['src'], BODY(24 * U, 500), INK), t, b(9.8), H - int(64 * U) - 34 * U - 70 * U)
    elif si == 3:   # the gap
        gb = block('gap', C['gap'], HEAD(hs * .86), WHITE, maxw=MAXW * (1 if TALL else .8))
        enter(fr, gb, t, b(12), mid - gb.height / 2)
    elif si == 4:   # the reason
        r1 = block('r1', C['r1'], HEAD(hs * .78), INK)
        r2 = block('r2', C['r2'], HEAD(hs * .78), INK)
        y0 = mid - (r1.height + 30 * U + r2.height) / 2
        if t < b(18):
            enter(fr, r1, t, b(16), y0)
        else:
            paste(fr, r1, SX, y0, a=.35)
        enter(fr, r2, t, b(18), y0 + r1.height + 30 * U, slam=True)
        if t >= b(18.4):   # ink underline draws under the answer
            p = ease((t - b(18.4)) / .3)
            yy = y0 + r1.height + 30 * U + r2.height + 6 * U
            if AR:
                d.rectangle([SX - r2.width * p, yy, SX, yy + 14 * U], fill=INK)
            else:
                d.rectangle([SX, yy, SX + r2.width * p, yy + 14 * U], fill=INK)
    elif si == 5:   # the excuses, as no-entry signs
        k = min(2, int((beat - 20) // 2)); t0 = b(20 + 2 * k)
        R = int(min(W, H) * (.36 if TALL else .34)); cx, cy = W / 2, mid
        p = back((t - t0) / .22)
        rr = R * (.86 + .14 * min(1.05, p))
        wd = int(30 * U)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=GOLD, width=wd)
        q = ease((t - t0 - .3) / .18)          # the slash, behind the word
        if q > 0:
            a = math.radians(45)
            x1, y1 = cx - rr * math.cos(a), cy - rr * math.sin(a)
            x2, y2 = x1 + (2 * rr * math.cos(a)) * q, y1 + (2 * rr * math.sin(a)) * q
            d.line([x1, y1, x2, y2], fill=GOLD, width=wd)
        word = C['ex'][k]
        size = 140 * U
        while tw(word, F(size, 'Alexandria', 800)) > rr * 1.55 and size > 40:
            size -= 4
        wb = block('ex', word, F(size, 'Alexandria', 800), WHITE, maxw=W, stroke=int(14 * U))
        paste(fr, wb, cx, cy - wb.height / 2 - 6 * U, a=ease((t - t0) / .15), anchor='center')
    elif si == 6:   # out of reach
        g1 = block('g1', C['g1'], HEAD(hs * .62), INK)
        g2 = block('g2', C['g2'], BODY(44 * U, 500), INK, maxw=MAXW * (1 if TALL else .7))
        g3 = block('g3', C['g3'], HEAD(hs * .44), INK, maxw=MAXW * (1 if TALL else .75))
        y0 = mid - (g1.height + 40 * U + g2.height + 40 * U + g3.height) / 2
        enter(fr, g1, t, b(26), y0, slam=True)
        enter(fr, g2, t, b(28), y0 + g1.height + 40 * U)
        enter(fr, g3, t, b(30), y0 + g1.height + 40 * U + g2.height + 40 * U)
    elif si == 7:   # the fix
        fb = block('fix', C['fix'], HEAD(hs * 1.05), INK, maxw=MAXW * (1 if TALL else .85))
        enter(fr, fb, t, b(32), mid - fb.height / 2, slam=True, dur=.3)
    elif si == 8:   # not as heroes
        h1 = block('h1', C['h1'], HEAD(hs * .55), (160, 163, 168))
        h2 = block('h2', C['h2'], HEAD(hs * .78), WHITE, maxw=MAXW * (1 if TALL else .82))
        y0 = mid - (h1.height + 36 * U + h2.height) / 2
        enter(fr, h1, t, b(36), y0)
        enter(fr, h2, t, b(38), y0 + h1.height + 36 * U)
    elif si == 9:   # the three offerings
        rows = []
        nf = F(78 * U, 'Unbounded', 800); tf = HEAD(hs * (.4 if not TALL else .36))
        for i, o in enumerate(C['off']):
            rows.append((block('on', f'0{i + 1}', nf, GOLD), block('ot', o, tf, INK, maxw=MAXW - 150 * U)))
        rh = [max(a.height, c.height) for a, c in rows]
        gapr = 34 * U
        total = sum(rh) + gapr * 2 * len(rows)
        y = mid - total / 2
        for i, (nb, tb) in enumerate(rows):
            t0 = b(40 + 2 * i)
            if t >= t0:
                p = ease((t - t0) / .3)
                d.rectangle([M, y, M + (W - 2 * M) * p, y + max(2, 3 * U)], fill=INK)
            enter(fr, nb, t, t0, y + gapr)
            enter(fr, tb, t, t0 + .06, y + gapr + 8 * U, x=(SX - 150 * U) if AR else (SX + 150 * U))
            y += rh[i] + gapr * 2
    else:   # end card
        lg = LG(True, 190 * U)
        nb = block('nm', C['name'], HEAD(hs * .5), WHITE)
        tk = TK('engineering change.', 1.1)
        tot = lg.height + 40 * U + nb.height + 70 * U + tk.height
        y0 = mid - tot / 2
        enter(fr, lg, t, b(46), y0, anchor='center', x=W / 2, slam=True)
        enter(fr, nb, t, b(46.8), y0 + lg.height + 40 * U, anchor='center', x=W / 2)
        if t >= b(47.8):
            p = ease((t - b(47.8)) / .3)
            paste(fr, tk, W / 2, y0 + lg.height + 40 * U + nb.height + 70 * U, a=p, rot=-2 * p, anchor='center')
    # hard cut flash: one frame of the next colour edge, like a sign flipping
    return fr.convert('RGB')


def render(fi):
    frame(fi).save(f'{TMP}/{fi:04d}.jpg', quality=92)
    return fi


if __name__ == '__main__':
    os.makedirs(TMP, exist_ok=True)
    if os.environ.get('FILM_STILLS'):
        for s in os.environ['FILM_STILLS'].split(','):
            frame(int(float(s) * FPS)).save(f'{TMP}/still_{s}.jpg', quality=90)
        sys.exit()
    n = int(T * FPS)
    with Pool(4) as p:
        for _ in p.imap_unordered(render, range(n), chunksize=8):
            pass
    hits = ','.join(f'{b(x):.3f}' for x in (20, 22, 24))
    wav = f'{TMP}/music.wav'
    subprocess.run(['python3', os.path.join(HERE, 'music2.py'), str(T), wav, hits], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{TMP}/%04d.jpg', '-i', wav,
                    '-c:v', 'libx264', '-preset', 'slow', '-crf', '23', '-pix_fmt', 'yuv420p',
                    '-af', 'alimiter=limit=0.63:level=false:attack=4:release=80', '-c:a', 'aac', '-b:a', '160k',
                    '-shortest', '-movflags', '+faststart', OUT], check=True)
    poster = OUT.replace('.mp4', '.jpg')
    frame(int((b(46) + 2.0) * FPS)).resize((W * 2 // 3, H * 2 // 3), Image.LANCZOS).save(poster, quality=86)
    print('film', OUT)
