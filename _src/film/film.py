"""OOS intro film: 20 s, 1920x1080, 30 fps, cut to a 128 BPM track (music.py).
Run:  python3 _src/film/film.py en|ar  [out.mp4]
Story: the excuses every business hears (struck through in gold), why OOS exists,
a snapshot of the four services, how we work, the OOS end card.
Needs: Pillow with raqm, numpy, ffmpeg; fonts Unbounded, Alexandria, Readex Pro in ~/.fonts."""
import os, sys, math, subprocess
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFilter, ImageFont

LANG = sys.argv[1] if len(sys.argv) > 1 else 'en'
AR = LANG == 'ar'
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, 'assets', 'film', f'oos-film-{LANG}.mp4')
TMP = os.environ.get('FILM_TMP', '/tmp/oosfilm')
W, H, FPS, T = 1920, 1080, 30, 20.0
BPM = 128
B = 60 / BPM
FD = os.path.expanduser('~/.fonts/')
INK, SOFT, GOLD, OCEAN, WHITE = (17, 18, 20), (244, 242, 237), (226, 168, 17), (26, 122, 163), (255, 255, 255)
MUT = (150, 153, 158)

_fc = {}


def F(size, fam='Unbounded', w=700):
    k = (size, fam, w)
    if k not in _fc:
        f = ImageFont.truetype(FD + fam + '.ttf', size, layout_engine=ImageFont.Layout.RAQM)
        try:
            f.set_variation_by_axes([w] if fam != 'ReadexPro' else [w, 0])
        except Exception:
            pass
        _fc[k] = f
    return _fc[k]


def head(size):  # headline face for this language
    return F(size, 'Alexandria', 800) if AR else F(size, 'Unbounded', 700)


def body(size, w=400):
    return F(size, 'Alexandria', 500) if AR else F(size, 'ReadexPro', w)


ARF = F(10, 'Alexandria', 800)
# ---------------- copy ----------------
C = {
 'en': dict(
   intro='Every business has its excuses',
   ex=[('بتهون.', 'It’ll work out.'), ('خلص، ما عليك.', 'Never mind.'), ('مشّيها هالمرة', 'Let it slide, this once.')],
   why1='So the same problems keep coming back',
   why2='We started OOS to fix the system, not the symptom',
   svc=[('Risk Management', 'Know what can go wrong, before it does'),
        ('Operations & Governance', 'Clear roles. Clear decisions'),
        ('Digital Enablement', 'Tools that fit how you work'),
        ('Workflow & Systems Setup', 'The same task, done right, every time')],
   how=['Listen', 'Find the rule', 'Build', 'Hand over'],
   name='Order of Systems', kick='What we do'),
 'ar': dict(
   intro='كل بزنس إله أعذاره',
   ex=[('بتهون.', ''), ('خلص، ما عليك.', ''), ('مشّيها هالمرة', '')],
   why1='وهيك نفس المشاكل بترجع كل مرة',
   why2='عشان هيك بلّشنا OOS: نصلّح النظام، مش العَرَض',
   svc=[('إدارة المخاطر', 'اعرفوا شو ممكن يخرب، قبل ما يخرب'),
        ('العمليات والحوكمة', 'أدوار واضحة. قرارات واضحة'),
        ('التمكين والتحول الرقمي', 'أدوات بتناسب طريقة شغلكم'),
        ('إعداد سير العمل والأنظمة', 'نفس الشغلة، صح، كل مرة')],
   how=['بنسمع', 'بنلاقي القاعدة', 'بنبني', 'بنسلّم'],
   name='ترتيب الأنظمة', kick='شو منعمل'),
}[LANG]

# ---------------- timeline (in beats) ----------------
b = lambda n: n * B
S_EX, S_WHY, S_SVC, S_HOW, S_END = b(4), b(13), b(17), b(33), b(37)


def ease(x):
    x = min(1, max(0, x)); return 1 - (1 - x) ** 3


def eio(x):
    x = min(1, max(0, x)); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2


def win(t, a, d=.35):  # 0 -> 1 over d seconds from a
    return ease((t - a) / d)


def isar(s):
    return any('\u0600' <= ch <= '\u06ff' for ch in s)


def tw(d, s, f):
    return d.textlength(s, font=f, direction='rtl', language='ar') if isar(s) else d.textlength(s, font=f)


def text_layer(s, f, fill, extra=60):
    """Render one line on its own transparent layer (so it can scale, blur and fade)."""
    d0 = ImageDraw.Draw(Image.new('L', (1, 1)))
    w = int(tw(d0, s, f)) + extra * 2
    asc, desc = f.getmetrics()
    h = asc + desc + extra * 2
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    kw = dict(direction='rtl', language='ar') if isar(s) else {}
    d.text((extra, extra), s, font=f, fill=fill + (255,), **kw)
    return im, (extra, extra, w - extra, extra + asc + desc)


_lc = {}


def L(key, s, f, fill):
    k = (key, s)
    if k not in _lc:
        _lc[k] = text_layer(s, f, fill)
    return _lc[k]


def put(fr, layer, cx, cy, a=1.0, sc=1.0, blur=0.0, dy=0.0):
    im, box = layer
    if a <= 0.01:
        return
    if sc != 1.0:
        im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC)
    if blur > .3:
        im = im.filter(ImageFilter.GaussianBlur(blur))
    if a < .999:
        al = im.getchannel('A').point(lambda v: int(v * a))
        im = im.copy(); im.putalpha(al)
    fr.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2 + dy)))


# ---------------- background: the OOS node field ----------------
import random
rnd = random.Random(11)
NODES = [(rnd.random(), rnd.random(), rnd.random() * 6.28, .3 + rnd.random() * .7) for _ in range(46)]
LOGO = Image.open(os.path.join(ROOT, 'logo-white.png')).convert('RGBA')


def field(t, energy, order):
    """order 0: scattered; 1: nodes line up on rows (the 'system')."""
    im = Image.new('RGBA', (W, H), INK + (255,))
    d = ImageDraw.Draw(im, 'RGBA')
    pts = []
    for i, (x, y, ph, sp) in enumerate(NODES):
        gx, gy = 0.08 + 0.84 * ((i % 12) / 11), 0.2 + 0.6 * ((i // 12) / 3)
        sx = x + .02 * math.sin(t * sp + ph) * (1 + energy)
        sy = y + .02 * math.cos(t * sp * .9 + ph) * (1 + energy)
        px, py = (sx + (gx - sx) * order) * W, (sy + (gy - sy) * order) * H
        pts.append((px, py))
    lim = 260
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            dx, dy = pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]
            dd = math.hypot(dx, dy)
            if dd < lim:
                o = (1 - dd / lim) * (.10 + .10 * energy) * (1 - order) ** 1.5
                d.line([pts[i], pts[j]], fill=SOFT + (int(255 * o),), width=1)
    for i, (px, py) in enumerate(pts):
        r = 2.4 if i % 7 else 4
        c = GOLD if i % 7 == 0 else SOFT
        d.ellipse([px - r, py - r, px + r, py + r], fill=c + (int(255 * (.35 + .4 * (i % 7 == 0))),))
    return im


def beat_pulse(t):
    if t < S_WHY:
        return 0
    k = ((t - S_WHY) % B) / B
    return math.exp(-k * 6)


# ---------------- glyphs for the four services (simple line drawings) ----------------
def glyph(d, i, cx, cy, s, p):
    """Draw service glyph i, progress p (0..1 draws it on)."""
    g = GOLD + (255,); w = max(2, int(5 * s))
    def ln(a, c, q):
        x0, y0 = a; x1, y1 = c
        d.line([(cx + x0 * s, cy + y0 * s), (cx + (x0 + (x1 - x0) * q) * s, cy + (y0 + (y1 - y0) * q) * s)], fill=SOFT + (230,), width=w)
    def dot(a, r=9, col=None):
        d.ellipse([cx + a[0] * s - r * s, cy + a[1] * s - r * s, cx + a[0] * s + r * s, cy + a[1] * s + r * s], fill=col or g)
    if i == 0:   # a line chart that rises, with a warning dot
        P = [(-90, 40), (-45, 10), (0, 22), (45, -25), (90, -45)]
        for k in range(len(P) - 1):
            q = min(1, max(0, p * 4 - k)); ln(P[k], P[k + 1], q)
        for k, a in enumerate(P):
            if p * 4 >= k: dot(a, 8, GOLD + (255,) if k == 4 else SOFT + (255,))
    elif i == 1:  # one hub routing to two roles
        ln((-90, 0), (0, 0), min(1, p * 2)); ln((0, 0), (90, -50), max(0, p * 2 - 1)); ln((0, 0), (90, 50), max(0, p * 2 - 1))
        dot((-90, 0), 10, SOFT + (255,)); dot((0, 0), 13)
        if p > .5: dot((90, -50), 10, SOFT + (255,)); dot((90, 50), 10, SOFT + (255,))
    elif i == 2:  # two tools connected
        ln((-70, 0), (70, 0), p)
        d.rounded_rectangle([cx - 115 * s, cy - 40 * s, cx - 35 * s, cy + 40 * s], radius=int(14 * s), outline=SOFT + (230,), width=w)
        if p > .6: d.rounded_rectangle([cx + 35 * s, cy - 40 * s, cx + 115 * s, cy + 40 * s], radius=int(14 * s), outline=GOLD + (255,), width=w)
    else:        # a loop of steps
        n = 6
        for k in range(n):
            a0 = -math.pi / 2 + k * 2 * math.pi / n
            if p * n >= k:
                x, y = math.cos(a0) * 70, math.sin(a0) * 70
                dot((x, y), 9, GOLD + (255,) if k == 0 else SOFT + (255,))
        d.arc([cx - 70 * s, cy - 70 * s, cx + 70 * s, cy + 70 * s], -90, -90 + 360 * p, fill=SOFT + (200,), width=w)


# ---------------- frame ----------------
def frame(fi):
    t = fi / FPS
    energy = .2 if t < S_WHY else .8
    order = 0 if t < S_SVC else eio((t - S_SVC) / (S_HOW - S_SVC)) * .55 + (eio((t - S_END) / 1.2) * .45 if t > S_END else 0)
    fr = field(t, energy, order)
    d = ImageDraw.Draw(fr, 'RGBA')
    pulse = beat_pulse(t)
    cx, cy = W / 2, H / 2

    # 1. intro line
    if t < S_EX + b(1):
        a = win(t, .25, .7) * (1 - win(t, S_EX - .1, .3))
        put(fr, L('intro', C['intro'], head(64), SOFT), cx, cy, a, 1 + .04 * (1 - win(t, .25, 1.2)), blur=8 * (1 - win(t, .25, .6)))
        # gold dot that blinks on the beat before the drop
        if a > .05:
            r = 7 + 4 * (0.5 + 0.5 * math.cos(t * 2 * math.pi / B))
            d.ellipse([cx - r, cy + 80 - r, cx + r, cy + 80 + r], fill=GOLD + (int(255 * a),))

    # 2. the three excuses: slam in, gold strike, stack, then fall away
    if S_EX - .05 <= t < S_WHY + .35:
        out = win(t, S_WHY - .05, .4)
        for i, (arl, en) in enumerate(C['ex']):
            t0 = S_EX + i * b(3)
            if t < t0:
                continue
            ap = win(t, t0, .22)
            y = cy - 20 + (i - 1) * (250 if not AR else 230)
            sc = 1.25 - .25 * ap
            lay = L('ex%d' % i, arl, F(104, 'Alexandria', 800), SOFT)
            dim = 1 - .45 * win(t, t0 + b(3), .3)  # earlier lines dim when the next arrives
            put(fr, lay, cx, y, ap * dim * (1 - out), sc, blur=10 * (1 - ap), dy=out * 160 * (i + 1))
            # strike
            sp = win(t, t0 + b(1), .25)
            if sp > 0 and out < 1:
                im, box = lay
                lw = (box[2] - box[0]) * 1.06
                x1 = cx + lw / 2; x0 = x1 - lw * sp
                yy = y + 8 + out * 160 * (i + 1)
                d.rounded_rectangle([x0, yy - 6, x1, yy + 6], radius=6, fill=GOLD + (int(255 * dim * (1 - out)),))
            if en:
                put(fr, L('exen%d' % i, en, F(28, 'ReadexPro', 400), MUT), cx, y + 100, ap * dim * (1 - out) * win(t, t0 + b(1), .3), dy=out * 160 * (i + 1))

    # 3. why OOS
    if S_WHY <= t < S_SVC + .3:
        a1 = win(t, S_WHY, .25) * (1 - win(t, S_WHY + b(2) - .05, .25))
        put(fr, L('why1', C['why1'], head(60), SOFT), cx, cy, a1, 1 + .08 * pulse * a1, blur=6 * (1 - win(t, S_WHY, .2)))
        a2 = win(t, S_WHY + b(2), .25) * (1 - win(t, S_SVC - .1, .3))
        put(fr, L('why2', C['why2'], head(46 if not AR else 54), SOFT), cx, cy - 20, a2, 1.08 - .08 * win(t, S_WHY + b(2), .4), blur=6 * (1 - win(t, S_WHY + b(2), .2)))
        if a2 > .05:
            ww = 120 * a2
            d.rounded_rectangle([cx - ww, cy + 70, cx + ww, cy + 78], radius=4, fill=GOLD + (int(255 * a2),))

    # 4. four services, one every 4 beats
    if S_SVC <= t < S_HOW + .3:
        k = min(3, int((t - S_SVC) / b(4)))
        t0 = S_SVC + k * b(4)
        ap = win(t, t0, .3); out = win(t, t0 + b(4) - .18, .2) if k < 3 else win(t, S_HOW - .1, .3)
        a = ap * (1 - out)
        dx = (1 - ap) * (-80 if AR else 80) + out * (60 if AR else -60)
        nm, line = C['svc'][k]
        # card
        cw, ch = 1500, 520
        x0, y0 = cx - cw / 2 + dx, cy - ch / 2 + 20
        d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=36, fill=(30, 31, 34, int(235 * a)), outline=SOFT + (int(40 * a),), width=2)
        # number + kicker
        num = L('n%d' % k, '0%d' % (k + 1), F(40, 'Unbounded', 700), GOLD)
        kx = x0 + cw - 120 if AR else x0 + 120
        put(fr, num, kx, y0 + 92, a)
        put(fr, L('kick', C['kick'], F(26, 'Alexandria', 500) if AR else F(24, 'ReadexPro', 600), MUT), (x0 + cw - 330 if AR else x0 + 300), y0 + 94, a)
        # glyph on one side, text on the other
        gx = x0 + 240 if AR else x0 + cw - 240
        if a > .05:
            gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            glyph(ImageDraw.Draw(gl, 'RGBA'), k, gx, y0 + ch / 2 + 20, 1.35, win(t, t0 + .1, b(3)))
            if a < .999:
                gl.putalpha(gl.getchannel('A').point(lambda v: int(v * a)))
            fr.alpha_composite(gl)
        tx = x0 + cw - 120 if AR else x0 + 120
        nl = L('s%d' % k, nm, head(58 if len(nm) < 20 else 50), SOFT)
        ll = L('l%d' % k, line, body(36), (200, 202, 206))
        for lay, yy, delay in ((nl, y0 + 250, 0), (ll, y0 + 360, .08)):
            im, box = lay
            wdt = box[2] - box[0]
            ccx = tx - wdt / 2 if AR else tx + wdt / 2
            aa = win(t, t0 + delay, .3) * (1 - out)
            put(fr, lay, ccx, yy, aa, 1, blur=5 * (1 - win(t, t0 + delay, .25)), dy=(1 - win(t, t0 + delay, .35)) * 24)
        # progress ticks
        for j in range(4):
            px = cx - 66 + j * 44
            on = j <= k
            d.rounded_rectangle([px, y0 + ch + 50, px + 34, y0 + ch + 55], radius=3, fill=(GOLD if on else SOFT) + (int(255 * (1 if on else .25) * (ap if t < S_HOW else 1 - out)),))

    # 5. how we work: one word per beat
    if S_HOW <= t < S_END + .2:
        k = min(3, int((t - S_HOW) / B))
        t0 = S_HOW + k * B
        a = win(t, t0, .12) * (1 - win(t, S_END - .08, .2))
        word = C['how'][k] + '.'
        put(fr, L('h%d' % k, word, head(150 if len(word) < 9 else 120), SOFT), cx, cy - 10, a, 1.12 - .12 * win(t, t0, .25), blur=8 * (1 - win(t, t0, .1)))
        for j in range(4):
            px = cx - 66 + j * 44
            d.ellipse([px + 12, cy + 150, px + 22, cy + 160], fill=(GOLD if j <= k else SOFT) + (int(255 * a * (1 if j <= k else .3)),))

    # 6. end card
    if t >= S_END:
        a = win(t, S_END, .5)
        lw = int(640 * (1.0 - .06 * (1 - a)))
        lg = LOGO.resize((lw, int(LOGO.height * lw / LOGO.width)), Image.LANCZOS)
        if a < .999:
            lg = lg.copy(); lg.putalpha(lg.getchannel('A').point(lambda v: int(v * a)))
        fr.alpha_composite(lg, (int(cx - lg.width / 2), int(cy - lg.height / 2 - 70)))
        put(fr, L('name', C['name'], F(54, 'Alexandria', 800) if AR else F(50, 'Unbounded', 500), SOFT), cx, cy + 110, win(t, S_END + .35, .5))
        put(fr, L('slg', 'engineering change.', F(34, 'ReadexPro', 400), MUT), cx, cy + 188, win(t, S_END + .7, .5))
        fade = win(t, T - .6, .6)
        if fade > 0:
            d.rectangle([0, 0, W, H], fill=INK + (int(255 * fade),))

    # beat flash (subtle) from the drop on
    if S_WHY <= t < S_END and pulse > .5:
        d.rectangle([0, 0, W, H], fill=SOFT + (int(10 * pulse),))
    return fr.convert('RGB')


def render(fi):
    frame(fi).save(f'{TMP}/{LANG}_{fi:04d}.jpg', quality=92)
    return fi


if __name__ == '__main__':
    os.makedirs(TMP, exist_ok=True); os.makedirs(os.path.dirname(OUT), exist_ok=True)
    if os.environ.get('FILM_STILLS'):
        for s in os.environ['FILM_STILLS'].split(','):
            frame(int(float(s) * FPS)).save(f'{TMP}/still_{LANG}_{s}.jpg', quality=90)
        sys.exit()
    n = int(T * FPS)
    with Pool(4) as p:
        for i, _ in enumerate(p.imap_unordered(render, range(n), chunksize=8)):
            pass
    cuts = [S_EX + i * b(3) for i in range(3)] + [S_WHY, S_WHY + b(2)] + [S_SVC + i * b(4) for i in range(4)] + [S_HOW + i * B for i in range(4)] + [S_END]
    subprocess.run(['python3', os.path.join(HERE, 'music.py'), str(T), f'{TMP}/music.wav', ','.join(f'{c:.3f}' for c in cuts)], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{TMP}/{LANG}_%04d.jpg', '-i', f'{TMP}/music.wav',
                    '-c:v', 'libx264', '-preset', 'slow', '-crf', '24', '-pix_fmt', 'yuv420p', '-af', 'alimiter=limit=0.63:level=false:attack=4:release=80', '-c:a', 'aac', '-b:a', '160k',
                    '-shortest', '-movflags', '+faststart', OUT], check=True)
    poster = OUT.replace('.mp4', '.jpg')
    frame(int((S_END + 1.4) * FPS)).resize((1280, 720), Image.LANCZOS).save(poster, quality=84)
    print('wrote', OUT, os.path.getsize(OUT))
