"""OOS film v3: one bilingual film (English leads, Arabic answers), in the look of the social campaign, cut to
music3.py (108 BPM). Every scene holds long enough to read both languages at a calm pace, so nobody has to pause.
Run:  python3 _src/film/film3.py wide|tall     wide = 1920x1080 (computers), tall = 1080x1920 (phones)
      FILM_STILLS=5,20 writes only those seconds as stills.
Story: work runs on memory > the numbers > the excuses > the reason > the proof > we bring order to work > what we do.
Figures, each checked at its source on 2026-12-24 and named on screen:
  98%          JEDCO, via The Jordan Times: firms of up to 19 staff are 98% of businesses in Jordan
  64%          GEM Jordan National Report 2023/2024, p. 44, fig. 14: lack of profitability, main reason for quitting (64.37%)
  5%           ACFE, Occupational Fraud 2026, p. 4: revenue lost to fraud each year (estimate); small firms, highest median loss
  1.5% > 0.8%  Haynes et al., NEJM 2009: deaths before and after a one-page surgical checklist, 8 hospitals, one in Amman
  70%          BCG, Where's the Value in AI?, 2024: AI challenges that come from people and processes
Needs: Pillow with raqm, numpy, ffmpeg; fonts Unbounded, Alexandria, ReadexPro in ~/.fonts."""
import os, sys, math, random, subprocess
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont

SHAPE = sys.argv[1] if len(sys.argv) > 1 else 'wide'
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
W, H = (1920, 1080) if SHAPE == 'wide' else (1080, 1920)
TALL = H > W
OUT = os.path.join(ROOT, 'assets', 'film', f'oos-film-both{"-tall" if TALL else ""}.mp4')
TMP = os.environ.get('FILM_TMP', '/tmp/oosfilm') + f'/both-{SHAPE}'
FPS, BPM = 30, 108
B = 60 / BPM
BAR = 4 * B
M = 150 if not TALL else 84
MW = W - 2 * M
FD = os.path.expanduser('~/.fonts/')
INK, SOFT, GOLD, WHITE, GREY = (17, 18, 20), (244, 242, 237), (226, 168, 17), (255, 255, 255), (150, 153, 158)
# scene: first bar, background, chapter, kicker English, kicker Arabic
SC = [(0, INK, 0, 'The habit', 'العادة'), (3, GOLD, 0, 'The number', 'الرقم'), (6, INK, 0, 'The number', 'الرقم'),
      (9, SOFT, 0, 'The risk', 'الخطر'), (12, INK, 1, 'The excuse', 'العذر'), (16, SOFT, 1, 'The reason', 'السبب'),
      (19, INK, 2, 'The proof', 'الدليل'), (23, GOLD, 3, 'What OOS does', 'شغلنا'), (26, INK, 3, 'The tools', 'الأدوات'),
      (29, SOFT, 3, 'What we do', 'شو منعمل'), (33, INK, 3, '', '')]
STOP = 36
T = STOP * BAR
_f, _b = {}, {}


def F(size, fam='Unbounded', w=800):
    k = (int(size), fam, w)
    if k not in _f:
        f = ImageFont.truetype(FD + fam + '.ttf', int(size), layout_engine=ImageFont.Layout.RAQM)
        f.set_variation_by_axes([w, 0] if fam == 'ReadexPro' else [w]); _f[k] = f
    return _f[k]


isar = lambda s: any('\u0600' <= c <= '\u06ff' for c in s)
kw = lambda s: dict(direction='rtl', language='ar') if isar(s) else {}
_d = ImageDraw.Draw(Image.new('L', (1, 1)))
tw = lambda s, f: _d.textlength(s, font=f, **kw(s))


def block(s, f, fill, maxw=None, lh=1.1, center=False):
    """Wrapped text on its own layer; Arabic lines sit right, English lines sit left."""
    k = (s, id(f), fill, maxw, center)
    if k in _b: return _b[k]
    lines, cur = [], ''
    for w_ in s.split(' '):
        t = (cur + ' ' + w_).strip()
        if not cur or tw(t, f) <= (maxw or MW): cur = t
        else: lines.append(cur); cur = w_
    lines.append(cur)
    a, de = f.getmetrics(); st = int((a + de) * lh); bw = int(max(tw(l, f) for l in lines)) + 12
    pad = int(a * .16) if isar(s) else 0                    # room for Arabic marks above the line
    im = Image.new('RGBA', (bw, st * (len(lines) - 1) + a + de + 10 + pad), fill + (0,)); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        x = (bw - tw(l, f)) / 2 if center else bw - 6 - tw(l, f) if isar(l) else 4
        d.text((x, i * st + pad), l, font=f, fill=fill + (255,), **kw(l))
    _b[k] = im
    return im


EN = lambda s, z, c, mw=None, **k: block(s, F(z), c, mw, **k)
AR = lambda s, z, c, mw=None, w=800, **k: block(s, F(z, 'Alexandria', w), c, mw, **k)
SM = lambda s, z, c, mw=None: block(s, F(z, 'Alexandria' if isar(s) else 'ReadexPro', 500), c, mw)
ease = lambda x: 1 - (1 - min(1, max(0, x))) ** 3


def back(x):
    x = min(1, max(0, x)); return 1 + 2.5 * (x - 1) ** 3 + 1.5 * (x - 1) ** 2


def paste(fr, im, x, y, a=1., sc=1., rot=0., anchor='l'):
    if a <= .01: return
    if abs(sc - 1) > .002: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC)
    if abs(rot) > .05: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if a < .995: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
    x -= im.width if anchor == 'r' else im.width / 2 if anchor == 'c' else 0
    fr.alpha_composite(im, (max(0, int(x)), max(0, int(y))))


def come(fr, im, t, t0, x, y, anchor='l', slam=False, dur=.4, a=1.):
    if t < t0: return
    p = (t - t0) / dur
    if slam: paste(fr, im, x, y, min(1, p * 3) * a, 1.14 - .14 * back(p), 0, anchor)
    else: paste(fr, im, x, y + 30 * (1 - ease(p)), ease(p) * a, 1, 0, anchor)


_l = {}
def LG(dark, h):
    if (dark, h) not in _l:
        s = Image.open(os.path.join(ROOT, 'logo-white.png' if dark else 'logo-black.png')).convert('RGBA')
        _l[(dark, h)] = s.resize((int(s.width * h / s.height), h), Image.LANCZOS)
    return _l[(dark, h)]


def ticket(s, z=58):
    f = F(z); w, h = int(tw(s, f) + 90), int(z * 1.95)
    im = Image.new('RGBA', (w + 14, h + 14), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, h], fill=GOLD + (255,))
    for x in (0, w): d.ellipse([x - 12, h / 2 - 12, x + 12, h / 2 + 12], fill=(0, 0, 0, 0))
    d.text((45, z * .33), s, font=f, fill=INK + (255,)); return im


def chrome(fr, d, bg, en, ar, src, t, t0):
    fg = WHITE if bg == INK else INK; ac = INK if bg == GOLD else GOLD; y = 64 if not TALL else 150
    if en:
        d.rectangle([M, y + 9, M + 15, y + 24], fill=ac)
        paste(fr, block(en.upper(), F(25, 'ReadexPro', 600), fg), M + 30, y - 1)
        paste(fr, block(ar, F(28, 'Alexandria', 600), fg), M + 30 + block(en.upper(), F(25, 'ReadexPro', 600), fg).width + 22, y - 9)   # beside the English: the close button sits top right
    lg = LG(bg == INK, 34); yb = H - (150 if not TALL else 300)
    if en: paste(fr, lg, M, yb)
    if src: come(fr, SM(src, 25, fg if bg != INK else (200, 200, 200)), t, t0, W - M, yb + 2, 'r')


def scattered(seed, n=24):
    r = random.Random(seed); return [(r.uniform(.04, .96), r.uniform(.05, .95), r.uniform(-28, 28)) for _ in range(n)]


SCAT = scattered(5)
top_ = lambda: 200 if not TALL else 330


def pair(fr, t, t0, en, ar, y, c, ze, za, gap=34, dt=.7, mw=None, slam=True):
    """English statement, then its Arabic answer on the other side. Returns the y below them."""
    e = EN(en, ze, c, mw); a = AR(ar, za, c, mw)
    come(fr, e, t, t0, M, y, slam=slam); come(fr, a, t, t0 + dt, W - M, y + e.height + gap, 'r')
    return y + e.height + gap + a.height


def high(en, ar, ze, za, gap=34, mw=None): return EN(en, ze, INK, mw).height + gap + AR(ar, za, INK, mw).height


def frame(fi):
    T_ = fi / FPS; si = max(i for i, s in enumerate(SC) if s[0] * BAR <= T_ + 1e-6)
    s0, bg, ch, ken, kar = SC[si]; t = T_ - s0 * BAR; fg = WHITE if bg == INK else INK
    fr = Image.new('RGBA', (W, H), bg + (255,)); d = ImageDraw.Draw(fr)
    big, mid_ = (104, 88) if not TALL else (92, 84); sub, suba = (52, 52) if not TALL else (50, 52); cy = H * (.47 if not TALL else .46)
    src = {1: 'JEDCO', 2: 'GEM Jordan National Report 2023/2024', 3: 'ACFE, Report to the Nations 2026',
           6: 'Haynes et al., New England Journal of Medicine, 2009', 8: 'BCG, Where’s the Value in AI?, 2024'}.get(si)
    chrome(fr, d, bg, ken, kar, src, t, 1.6)
    if si == 0:                                             # work that lives in one head
        if t < BAR * 1.5:
            A, Q = 'Every business runs on something.', 'كل شغل ماشي على إشي.'; h = high(A, Q, big, mid_); pair(fr, t, .1, A, Q, cy - h / 2, WHITE, big, mid_, slam=False)
        else:
            A, Q = 'Too often, one person’s memory.', 'وكثير مرات، على ذاكرة شخص واحد.'; h = high(A, Q, big, mid_); pair(fr, t, BAR * 1.5, A, Q, cy - h / 2, GOLD, big, mid_, slam=False)
    elif si in (1, 2, 3, 8):                                # the numbers
        num, en, ar = {1: ('98%', 'of businesses in Jordan are micro or small.', 'من البزنسات بالأردن صغيرة أو متناهية الصغر.'),
                       2: ('64%', 'of people who quit a business in Jordan say the main reason was that it wasn’t making money.', 'من اللي تركوا بزنسهم بالأردن: ما كان يربح.'),
                       3: ('5%', 'of revenue is lost to fraud every year, experts estimate.', 'من الإيراد بيروح احتيال. وخسارة الصغار أعلى.'),
                       8: ('70%', 'of what holds AI back is people and process, not technology.', 'من مشاكل الذكاء الاصطناعي سببها طريقة الشغل، مش الأداة.')}[si]
        nc = GOLD if si in (2, 8) else INK
        zn = 330 if not TALL else 300; nb = EN(num, zn, nc, lh=1)
        if t < .9:                      # the number counts up, then lands
            nb = EN(f'{int(int(num[:-1]) * ease(t / .85))}%', zn, nc, lh=1)
        mw = MW if TALL else 1000; e = EN(en, 46 if si == 2 and not TALL else sub, fg, mw); a = AR(ar, suba, fg, mw)
        x = M; vis = 420 if TALL else 0
        y = cy - (nb.height + 10 + e.height + 30 + a.height + (vis + 50 if TALL else 0)) / 2
        paste(fr, nb, x - 8, y, min(1, t * 6)); y += nb.height + 10
        come(fr, e, t, .8, x, y); y += e.height + 30; come(fr, a, t, 1.6, (W - M) if TALL else x + mw, y, 'r'); y += a.height + 50
        vx, vy, vs = (M, y, 420) if TALL else (W - M - 470, cy - 235, 470)
        if TALL and si in (2, 8): vx = (W - vs) / 2
        if si == 1:                                         # 50 dots, 49 of them full: 98%
            cols = 10; g = (MW if TALL else 470) / cols
            for i in range(50):
                p = ease((t - 1 - i * .02) / .25)
                if p > 0:
                    cx_, cy_ = vx + (i % cols + .5) * g, vy + (i // cols + .5) * g + (0 if TALL else 110); r = g * .33 * p
                    d.ellipse([cx_ - r, cy_ - r, cx_ + r, cy_ + r], fill=INK if i < 49 else None, outline=INK, width=3)
        elif si == 3:                                       # a wall of 20 coins, one of them walks away: 5%
            cols = 5; g = (MW * .8 if TALL else 470) / cols; vx = (W - g * cols) / 2 if TALL else vx
            for i in range(20):
                p = ease((t - .8 - i * .03) / .25); go = ease((t - 3) / .9) if i == 9 else 0
                if p > 0:
                    cx_, cy_ = vx + (i % cols + .5) * g + go * g * .62, vy + (i // cols + .5) * g * (.84 if TALL else 1) + (0 if TALL else 40) - go * g * .5; r = g * .38 * p
                    d.ellipse([cx_ - r, cy_ - r, cx_ + r, cy_ + r], fill=GOLD if i == 9 else INK)
        else:                                               # ring
            v = .64 if si == 2 else .7; p = ease((t - .5) / 1.2); c, o = GOLD, (58, 60, 64); w_ = 62
            d.arc([vx, vy, vx + vs, vy + vs], 0, 360, fill=o, width=w_); d.arc([vx, vy, vx + vs, vy + vs], -90, -90 + 360 * v * p, fill=c, width=w_)
    elif si == 4:                                           # the excuses, as no-entry signs, with what they mean
        k = min(2, int(t / (5 * B))); q = t - k * 5 * B
        ar, en = [('بتهون.', 'It’ll sort itself out.'), ('خلص، ما عليك.', 'Leave it, don’t worry.'), ('مشّيها هالمرة.', 'Let it slide this once.')][k]
        if t < 15 * B:
            R = 300 if not TALL else 350; cx_, cc = W / 2, cy - (30 if not TALL else 60); r = R * (.88 + .12 * back(q / .3))
            d.ellipse([cx_ - r, cc - r, cx_ + r, cc + r], outline=GOLD, width=30); s = ease((q - .55) / .25)
            if s > 0:
                z = r * .7071 - 8; d.line([cx_ - z, cc - z, cx_ - z + 2 * z * s, cc - z + 2 * z * s], fill=GOLD, width=30)
            z = 128
            while tw(ar, F(z, 'Alexandria', 800)) > r * 1.65: z -= 4
            f = F(z, 'Alexandria', 800); ws = tw(ar, f); dd = ImageDraw.Draw(fr)
            dd.text((cx_ - ws / 2, cc - z * .72), ar, font=f, fill=WHITE, stroke_width=14, stroke_fill=INK, **kw(ar))
            come(fr, SM(en, 46, (215, 215, 215)), q, .35, cx_, cc + R + 34, 'c')
    elif si == 5:                                           # the turn
        A, Q, C, D = 'Not for lack of effort.', 'مش من قلّة تعب.', 'For lack of order.', 'من قلّة ترتيب.'
        z, za = (84, 74) if not TALL else (72, 74); h1, h2 = high(A, Q, z, za, 18), high(C, D, z, za, 18); y = cy - (h1 + 70 + h2) / 2
        dim = 1 - .62 * ease((t - 3.2) / .5); e, a = EN(A, z, INK), AR(Q, za, INK)
        come(fr, e, t, .2, M, y, a=dim); come(fr, a, t, .8, W - M, y + e.height + 18, 'r', a=dim); pair(fr, t, 6 * B, C, D, y + h1 + 70, INK, z, za, 18, .5)
    elif si == 6:                                           # one page of order: the surgical checklist
        A, Q = 'Eight hospitals, one of them in Amman. One checklist.', 'ثماني مستشفيات، وحدة منها بعمّان. ورقة وحدة.'
        z, za = (58, 58) if not TALL else (54, 56); e, a = EN(A, z, WHITE, MW if TALL else 1250), AR(Q, za, WHITE, MW); y = 170 if not TALL else 300
        come(fr, e, t, .1, M, y); come(fr, a, t, .8, W - M, y + e.height + 16, 'r'); y += e.height + a.height + (70 if not TALL else 110)
        for i, (v, en, ar, c) in enumerate(((1.5, 'Surgery deaths without it', 'وفيات العمليات بدونها', GREY), (.8, 'With it', 'معها', GOLD))):
            q = t - 2.2 - i * 1.8; bh = 120 if not TALL else 150
            if q > 0:
                p = ease(q / .9); full = MW - (360 if not TALL else 330); x2 = M + full * v / 1.5 * p; d.rectangle([M, y, x2, y + bh], fill=c)
                paste(fr, EN(f'{v * p:.1f}%', 96 if not TALL else 84, c), x2 + 28, y + bh / 2 - (62 if not TALL else 54))
                paste(fr, SM(en, 36, WHITE), M, y + bh + 14); paste(fr, SM(ar, 38, WHITE), W - M, y + bh + 10, anchor='r')
            y += bh + (95 if not TALL else 130)
    elif si == 7:                                           # scattered pieces snap into a grid: we bring order to work
        n = len(SCAT); cols = 12 if not TALL else 6; g = MW / cols; rows = n // cols; y0 = (190 if not TALL else 320); k = ease((t - .15) / .75)
        for i, (sx, sy, sr) in enumerate(SCAT):
            gx, gy = M + (i % cols + .5) * g, y0 + (i // cols + .5) * g * .8; px, py = sx * W, sy * H
            x, y, r = px + (gx - px) * k, py + (gy - py) * k, sr * (1 - k); w2, h2 = g * .42, g * .3
            a = math.radians(r); pts = [(x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)) for u, v in ((-w2, -h2), (w2, -h2), (w2, h2), (-w2, h2))]
            d.polygon(pts, fill=INK if i % 5 else SOFT)
        A, Q = 'We bring order to work.', 'منرتّب الشغل.'; z, za = (112, 100) if not TALL else (100, 104)
        yy = y0 + rows * g * .8 + (60 if not TALL else 90); pair(fr, t, .85, A, Q, yy, INK, z, za, 24, .8)
    elif si == 9:                                           # what we do, one area per bar
        st = [('Risk & operations.', 'المخاطر والتشغيل.'), ('Digital & AI.', 'الرقمي والذكاء الاصطناعي.'), ('Governance & systems.', 'الحوكمة والأنظمة.')]
        z, za = (68, 60) if not TALL else (58, 58); rh = 250 if not TALL else 400; y = cy - rh * 1.5 + 30
        for i, (en, ar) in enumerate(st):
            q = t - i * BAR
            if q >= 0:
                d.rectangle([M, y, M + MW * ease(q / .5), y + 4], fill=INK); come(fr, EN(f'0{i + 1}', 80, GOLD), q, 0, M, y + 34)
                e = EN(en, z, INK, MW - 200); come(fr, e, q, .1, M + 200, y + 44); a = AR(ar, za, INK, MW - 200); come(fr, a, q, .6, W - M, y + 40 + e.height - (18 if not TALL else 0), 'r')
            y += rh
    else:                                                   # end card
        lg = LG(True, 180); a, b_, tk = EN('Order of Systems.', 60, WHITE), AR('ترتيب الأنظمة.', 60, WHITE), _b.setdefault('tk', ticket('engineering change.')); y = cy - 300
        come(fr, lg, t, 0, W / 2, y, 'c', True); come(fr, a, t, .5, W / 2, y + 235, 'c'); come(fr, b_, t, .9, W / 2, y + 325, 'c')
        if t > 1.5: p = ease((t - 1.5) / .4); paste(fr, tk, W / 2, y + 470, p, 1, -2 * p, 'c')
    return fr.convert('RGB')


def render(fi): frame(fi).save(f'{TMP}/{fi:04d}.jpg', quality=93, subsampling=0)


if __name__ == '__main__':
    os.makedirs(TMP, exist_ok=True)
    if os.environ.get('FILM_STILLS'):
        for s in os.environ['FILM_STILLS'].split(','): frame(int(float(s) * FPS)).save(f'{TMP}/still_{float(s):05.1f}.jpg', quality=88)
        sys.exit()
    n = int(T * FPS)
    with Pool(4) as p:
        for _ in p.imap_unordered(render, range(n), chunksize=12): pass
    wav = f'{TMP}/music.wav'; subprocess.run([sys.executable, os.path.join(HERE, 'music3.py'), wav], check=True)
    keys = ','.join(f'{s[0] * BAR:.3f}' for s in SC)          # a clean cut point at every scene, so chapters open sharp
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{TMP}/%04d.jpg', '-i', wav, '-c:v', 'libx264', '-preset', 'medium', '-crf', '24',
                    '-tune', 'animation', '-pix_fmt', 'yuv420p', '-force_key_frames', keys, '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', OUT], check=True)
    frame(int((33 * BAR + 3) * FPS)).resize((W * 2 // 3, H * 2 // 3), Image.LANCZOS).save(OUT.replace('.mp4', '.jpg'), quality=86)
    print(OUT, round(T, 1), 's')
