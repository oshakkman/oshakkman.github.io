"""Score for the bilingual OOS film (film3.py), 108 BPM, D minor. Plain synthesis, numpy only.
Idea: the rhythm tells the story. It starts loose and scattered (hand drum and oud that never quite lock),
falls apart under the excuses, goes quiet for the turn, and snaps into one tight groove when order arrives.
Run: python3 music3.py OUT.wav"""
import sys, wave
import numpy as np

SR, BPM = 44100, 108
B = 60 / BPM
BAR = 4 * B
# first bar of each scene; must match SC in film3.py
S = dict(hook=0, n98=3, n64=6, n5=9, exc=12, turn=16, check=19, order=23, ai=26, areas=29, end=33, stop=36)
T = S['stop'] * BAR
N = int(SR * (T + 3))
rng = np.random.default_rng(12)
drums, bass, room = np.zeros(N), np.zeros(N), np.zeros(N)
duck = np.ones(N)


def put(buf, sig, t, g=1.0):
    i = int(max(0, t) * SR); j = min(N, i + len(sig))
    if i < N:
        buf[i:j] += sig[:j - i] * g


def nt(m): return 440 * 2 ** ((m - 69) / 12)
def tt(d): return np.arange(int(d * SR)) / SR
def noise(n): return rng.standard_normal(n)


def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X * (1 / (1 + (lo / np.maximum(f, 1)) ** 4)) * (1 / (1 + (f / hi) ** 4)), len(x))


# ---------- instruments ----------
def pluck(m, dur=1.6, bright=.5):
    """oud: two strings of one course, slightly apart (Karplus-Strong), with a soft wooden body"""
    out = np.zeros(int(dur * SR))
    for det in (.9985, 1.0015):
        p = int(SR / (nt(m) * det)); n = len(out)
        y = np.zeros(n + p + 1); ex = noise(p + 1); ex = band(np.tile(ex, 4), 60, 1200 + 3800 * bright)[:p + 1]
        y[:p + 1] = ex / (np.max(np.abs(ex)) + 1e-9)
        i = p + 1
        while i < len(y):          # one period at a time
            j = min(i + p - 1, len(y)); y[i:j] = .996 * (.55 * y[i - p:j - p] + .45 * y[i - p - 1:j - p - 1]); i = j
        out += y[:n]
    t = tt(dur)
    return (out + .3 * band(out, 180, 420)) * np.minimum(1, t / .002) * np.exp(-t / .7) * .5


def doum(g=1.0):
    t = tt(.5); f = 72 + 60 * np.exp(-t / .03)
    return g * (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .16) + band(noise(len(t)), 200, 900) * np.exp(-t / .012) * .5)


def tek(g=1.0):
    t = tt(.16)
    return g * (band(noise(len(t)), 1400, 6500) * np.exp(-t / .018) * .9 + (np.sin(2 * np.pi * 860 * t) + .6 * np.sin(2 * np.pi * 1490 * t)) * np.exp(-t / .03) * .35)


def kick():
    t = tt(.4); f = 47 + 110 * np.exp(-t / .025)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .2) + band(noise(len(t)), 1500, 6000) * np.exp(-t / .004) * .25


def clap():
    t = tt(.3); e = sum(np.where(t >= o, np.exp(-(t - o) / .01), 0) for o in (0, .012, .024)) + np.exp(-t / .09) * .5
    return band(noise(len(t)), 900, 5200) * e * .8


def hat(o=False):
    t = tt(.22 if o else .05); return band(noise(len(t)), 7000, 15000) * np.exp(-t / (.08 if o else .013)) * .5


def sub(m, d):
    t = tt(d); s = np.tanh(1.5 * np.sin(2 * np.pi * nt(m) * t) + .3 * np.sin(4 * np.pi * nt(m) * t))
    return s * np.minimum(1, t / .008) * np.minimum(1, (d - t) / .05)


def pad(ms, d, a=.5, r=.8, bright=5):
    t = tt(d); o = np.zeros(len(t))
    for m in ms:
        for k, det in enumerate((.997, 1.0, 1.003)):
            ph = 2 * np.pi * nt(m) * det * t + k
            o += sum(np.sin(h * ph) / h ** 1.6 for h in range(1, bright + 1))
    return o * np.minimum(1, t / a) * np.minimum(1, np.maximum(0, d - t) / r) / (3 * len(ms))


def hit(g=1.0):
    t = tt(1.8)
    return g * (np.sin(2 * np.pi * np.cumsum(38 + 50 * np.exp(-t / .06)) / SR) * np.exp(-t / .5) + band(noise(len(t)), 80, 700) * np.exp(-t / .09) * .8)


# ---------- harmony ----------
CH = [(62, 65, 69), (58, 62, 65), (53, 57, 60), (60, 64, 67)]      # Dm  Bb  F  C
RT = [38, 34, 41, 36]
RIFF = [[(0, 62), (.75, 65), (1.5, 64), (2, 62), (3, 57)], [(0, 58), (.75, 62), (1.5, 65), (2.5, 64), (3, 62)],
        [(0, 60), (.75, 65), (1.5, 69), (2, 67), (3, 65)], [(0, 64), (.75, 67), (1.5, 64), (2.5, 62), (3, 60)]]
MAQ = [(0, 'd'), (.5, 't'), (1.5, 't'), (2, 'd'), (3, 't')]
at = lambda bar, beat=0: bar * BAR + beat * B


def perc(bar, loose=0., fills=False, g=1.0):
    for q, k in MAQ:
        put(drums, doum() if k == 'd' else tek(), at(bar, q) + rng.uniform(-loose, loose), g * (.8 if k == 'd' else .55))
    if fills:
        for q in (.75, 1, 1.25, 2.5, 2.75, 3.25, 3.5, 3.75):
            put(drums, tek(.5), at(bar, q) + rng.uniform(-loose, loose), g * rng.uniform(.2, .42))


def oud(bar, loose=0., g=.5, up=0):
    for q, m in RIFF[bar % 4]:
        put(room, pluck(m + up), at(bar, q) + rng.uniform(-loose, loose), g)


def beat(bar, claps=True, hats=True, g=1.0):
    for q in range(4):
        put(drums, kick(), at(bar, q), .85 * g); i = int(at(bar, q) * SR); w = int(.26 * SR)
        duck[i:i + w] = np.minimum(duck[i:i + w], .4 + .6 * np.linspace(0, 1, w) ** 1.4)
        if hats:
            put(drums, hat(True), at(bar, q + .5), .42 * g)
            for e in (.25, .75): put(drums, hat(), at(bar, q + e), .3 * g)
        if claps and q % 2: put(drums, clap(), at(bar, q), .6 * g)


def line(bar, g=.5):
    r = RT[bar % 4]
    for q, d, o in ((0, .7, 0), (1.5, .45, 0), (2.5, .45, 12), (3.25, .6, 0)): put(bass, sub(r + o, d * B), at(bar, q), g)


# 1) hook: one tired heartbeat, a clock, scattered plucks
put(room, pad((38, 50, 57), at(3) + 1, a=1.2, r=1.2, bright=3), 0, .5)
for bar in range(0, 3):
    put(drums, doum(.8), at(bar), .7); put(drums, doum(.5), at(bar, .45), .6)
    for q in range(8): put(drums, tek(.25 if q % 2 else .4), at(bar, q / 2), .3)
for t, m in ((.5, 69), (1.9, 65), (2.3, 74), (3.9, 62), (4.5, 70), (5.0, 67), (5.8, 64)): put(room, pluck(m, 1.8, .8), t, .34)
# 2) the numbers: a groove, but loose; every number lands on a hit
for bar in range(S['n98'], S['n64']):
    perc(bar, .018, bar > S['n98']); oud(bar, .012, .5); line(bar, .42)
    put(room, pad(CH[bar % 4], BAR + .3), at(bar), .22)
for bar in range(S['n64'], S['exc']):
    perc(bar, .03, bar % 2 == 1, .8); line(bar, .55); put(room, pad([m - 12 for m in CH[bar % 4]], BAR + .3), at(bar), .4)
    put(drums, kick(), at(bar), .8); put(drums, clap(), at(bar, 2), .5)
    if bar % 3 != 2: oud(bar, .03, .38)
for k in ('n98', 'n64', 'n5', 'check'): put(room, hit(1.1), at(S[k]), .8)
# 3) the excuses: the groove stops; three hits, then only a clock ticking faster
for k in range(3):
    t = at(S['exc'], 5 * k); put(room, hit(1.3), t, 1.0); put(room, pad((38, 45, 50, 53 - k), 2.2, a=.02, r=1.6), t, .8)
    put(drums, tek(1), t + .32 * B, .8)
    for q in range(2, 5):
        for s in range(k + 1): put(drums, tek(.6), t + (q + s / (k + 1)) * B, .35)
# 4) the turn: nearly silent, one oud line, room to read
put(room, pad((50, 57, 62, 65), 3 * BAR + .5, a=1.2, r=1.0, bright=3), at(S['turn']), .4)
for q, m in ((.5, 62), (2, 65), (3, 64), (4, 69), (6, 67), (7, 65), (8, 62), (9.5, 64), (10.5, 65)): put(room, pluck(m, 2.4, .35), at(S['turn'], q), .6)
put(drums, doum(1), at(S['turn'], 6), .9)
# 5) the checklist: the pattern finds its time and builds
for i, bar in enumerate(range(S['check'], S['order'])):
    perc(bar, .012 * (3 - i) / 3, i > 1, .6 + .12 * i); line(bar, .4 + .05 * i); put(room, pad(CH[bar % 4], BAR + .3), at(bar), .26 + .06 * i)
    if i: oud(bar, 0, .4)
    for q in range(4): put(drums, kick(), at(bar, q), .3 + .12 * i)
n = int(2 * BAR * SR); r = band(noise(n), 900, 9000) * (np.arange(n) / n) ** 2.6
r[-int(.5 * B * SR):] = 0; put(room, r, at(S['order'] - 2), .5)
for i in range(16): put(drums, clap(), at(S['order'] - 1) + i * B / 4 * .97, .1 + .03 * i)
# 6) order: everything locks, then each area adds a layer
put(room, hit(1.5), at(S['order']), 1.1)
for bar in range(S['order'], S['end']):
    k = bar - S['areas']
    beat(bar); perc(bar, 0, True, .75); line(bar, .62); oud(bar, 0, .62)
    if k >= 0: oud(bar, 0, .3, 12)
    put(room, pad([m + (12 if k >= 1 else 0) for m in CH[bar % 4]], BAR + .25, a=.05, r=.3, bright=7), at(bar), .42)
put(room, hit(1), at(S['ai']), .7)
for i in range(3): put(room, hit(.8), at(S['areas'] + i), .55)
# 7) end card: two calm bars and one last chord
put(room, hit(1.5), at(S['end']), 1.1); put(drums, kick(), at(S['end']), 1)
put(room, pad((38, 50, 57, 62, 65, 69), 3 * BAR, a=.03, r=2.6, bright=6), at(S['end']), .75)
for i, m in enumerate((62, 65, 69, 74, 77)): put(room, pluck(m, 3), at(S['end'], i * .25), .55)
for q, m in ((4, 69), (5, 67), (6, 65), (7, 64), (8, 62)): put(room, pluck(m, 3, .4), at(S['end'], q), .5)
put(drums, doum(1), at(S['end'], 8), .9)

# ---------- mix ----------
irn = int(1.5 * SR); ti = np.arange(irn) / SR
ir = band(noise(irn), 150, 5000) * np.exp(-ti / .38); ir[:int(.015 * SR)] = 0; ir /= np.sqrt(np.sum(ir ** 2))
L = 1 << int(np.ceil(np.log2(N + irn)))
hall = np.fft.irfft(np.fft.rfft(room + drums * .12, L) * np.fft.rfft(ir, L), L)[:N]
nrm = lambda x: x / (np.percentile(np.abs(x), 99.9) + 1e-9)
dl = int(.011 * SR); hl, hr = hall, np.roll(hall, dl)
def side(h): return np.tanh((nrm(room) * .5 + nrm(h) * .2) * duck + nrm(bass) * .3 * duck + nrm(drums) * .5)
st = np.stack([side(hl), side(hr)], 1)[:int(T * SR)]
fo = int(1.6 * SR); st[-fo:] *= (np.linspace(1, 0, fo) ** 1.4)[:, None]
st *= .86 / np.max(np.abs(st))
with wave.open(sys.argv[1] if len(sys.argv) > 1 else 'music3.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
print('music3', round(T, 2), 's')
