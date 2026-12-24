"""Score for the OOS film v2: orchestra and choir over a deep house beat, 124 BPM, A minor.
Run: python3 music2.py SECONDS OUT.wav "hit,hit,..."   (hit times in seconds get an orchestral hit)
Built from plain synthesis (numpy only), so it can be re-rendered any time."""
import sys, wave
import numpy as np

SR = 44100
BPM = 124
B = 60 / BPM
T = float(sys.argv[1]) if len(sys.argv) > 1 else 26.0
OUT = sys.argv[2] if len(sys.argv) > 2 else 'music.wav'
HITS = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 and sys.argv[3] else []
# sections, in beats (must match film2.py)
BEAT_IN, EXC, BREAK, DROP, END = 4, 20, 26, 32, 46
N = int(SR * (T + 3))
rng = np.random.default_rng(7)
dry = np.zeros(N)      # drums and bass: no reverb
wet = np.zeros(N)      # orchestra and choir: sent to the hall
duck = np.ones(N)      # house pump on the orchestra


def at(beat):
    return beat * B


def put(buf, sig, t, g=1.0):
    i = int(t * SR)
    if i >= N or i < 0:
        return
    j = min(N, i + len(sig))
    buf[i:j] += sig[:j - i] * g


def nt(m):
    return 440 * 2 ** ((m - 69) / 12)


def adsr(n, a, r, s=1.0):
    e = np.full(n, s)
    ai, ri = min(n, int(a * SR)), min(n, int(r * SR))
    if ai:
        e[:ai] = np.linspace(0, s, ai)
    if ri:
        e[-ri:] *= np.linspace(1, 0, ri)
    return e


def hp(x, k=1):
    for _ in range(k):
        x = np.diff(x, prepend=0)
    return x


def lp(x, a=.15):
    """one-pole low-pass"""
    y = np.empty_like(x); acc = 0.0
    # vectorised enough for short signals: use cumulative filter via lfilter-like loop on chunks
    for i in range(len(x)):
        acc += a * (x[i] - acc); y[i] = acc
    return y


# ---------- voices ----------
FORM = [(800, 80, 1.0), (1150, 90, .5), (2900, 120, .25), (3900, 130, .2)]  # "ah"


def formant_gain(f):
    return sum(g / (1 + ((f - c) / bw) ** 2) for c, bw, g in FORM) + .02


def choir(m, dur, a=.35, r=.9, voices=5):
    n = int(dur * SR); t = np.arange(n) / SR
    out = np.zeros(n)
    f0 = nt(m)
    for v in range(voices):
        det = 1 + (v - voices / 2) * .0035
        vib = 1 + .004 * np.sin(2 * np.pi * (5.2 + v * .23) * t + v)
        ph = 2 * np.pi * f0 * det * np.cumsum(vib) / SR
        for h in range(1, 40):
            fh = f0 * h
            if fh > 5000:
                break
            out += np.sin(h * ph + v * h) * formant_gain(fh) / h ** .6
    out *= adsr(n, a, r) / voices
    breath = hp(rng.standard_normal(n), 1) * .004 * adsr(n, a, r)
    return out * .5 + breath


def strings(m, dur, a=.25, r=.6, voices=4, bright=10):
    n = int(dur * SR); t = np.arange(n) / SR
    out = np.zeros(n); f0 = nt(m)
    for v in range(voices):
        det = 1 + (v - voices / 2) * .004
        vib = 1 + .003 * np.sin(2 * np.pi * (5.8 + v * .3) * t + v * 2)
        ph = 2 * np.pi * f0 * det * np.cumsum(vib) / SR
        for h in range(1, bright + 1):
            out += np.sin(h * ph + v) / h * (.82 ** h)
    return out * adsr(n, a, r) / voices


def spicc(m):
    """short string note for the ostinato"""
    n = int(B / 2 * SR * .9); t = np.arange(n) / SR
    f0 = nt(m); out = np.zeros(n)
    for v in range(3):
        ph = 2 * np.pi * f0 * (1 + (v - 1) * .003) * t
        for h in range(1, 9):
            out += np.sin(h * ph + v) / h * (.8 ** h)
    return out * np.exp(-t / .07) * np.minimum(1, t / .004) / 3


def brass(m, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    f0 = nt(m); out = np.zeros(n)
    bright = np.exp(-t / .25) * .7 + .3
    for h in range(1, 16):
        out += np.sin(2 * np.pi * f0 * h * t) / h * bright ** (h / 4)
    return out * adsr(n, .02, .3) * np.exp(-t / .9)


def timp(m=40, g=1.0):
    n = int(1.6 * SR); t = np.arange(n) / SR
    f = nt(m) * (1 + .25 * np.exp(-t / .05))
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = (np.sin(ph) + .4 * np.sin(ph * 1.5) + .2 * np.sin(ph * 2)) * np.exp(-t / .55)
    thud = lp(rng.standard_normal(n), .08) * np.exp(-t / .04) * 3
    return (body + thud) * g


def kick(g=1.0):
    n = int(.45 * SR); t = np.arange(n) / SR
    f = 46 + 95 * np.exp(-t / .028)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * np.exp(-t / .22) + np.sin(ph * 2) * np.exp(-t / .01) * .15) * g


def clap():
    n = int(.3 * SR); t = np.arange(n) / SR
    nz = hp(rng.standard_normal(n), 2) * .3
    e = np.zeros(n)
    for o in (0, .011, .022):
        e += np.where(t >= o, np.exp(-(t - o) / .011), 0)
    e += np.exp(-t / .12) * .5
    return nz * e


def hat(open_=False):
    n = int((.25 if open_ else .05) * SR); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 3) * np.exp(-t / (.09 if open_ else .014)) * .09


def sub(m, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    f0 = nt(m)
    s = np.sin(2 * np.pi * f0 * t) + .25 * np.sin(4 * np.pi * f0 * t)
    return np.tanh(1.6 * s) * adsr(n, .006, .05) * np.exp(-t / .5)


# ---------- harmony: Am  F  C  G  (one chord per bar) ----------
CH = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]
ROOT = [45, 41, 48, 43]
bars = int(END / 4) + 1


def chord_at(beat):
    return int(beat // 4) % 4


# 1) opening: timpani hit, choir chord swells (who we are)
put(wet, timp(33, 1.6), 0)
for m in (45, 57, 64, 69, 72):
    put(wet, choir(m, at(BEAT_IN) + .6, a=.12, r=.6), 0, .8)
    put(wet, brass(m, 1.4), 0, .18)
put(wet, strings(45, at(BEAT_IN) + .5, a=.1, r=.5), 0, .35)

# 2) the numbers and the reason: strings ostinato + deep house beat
for beat in range(BEAT_IN, BREAK):
    c = chord_at(beat)
    for k in range(2):  # 8ths
        m = CH[c][(beat * 2 + k) % 3] + 12
        put(wet, spicc(m), at(beat + k / 2), .32)
for bar in range(BEAT_IN // 4, BREAK // 4 + 1):
    c = bar % 4; t0 = at(bar * 4); d = min(4, BREAK - bar * 4)
    if d <= 0:
        continue
    for m in CH[c]:
        put(wet, strings(m, at(d) + .2, a=.4, r=.5, bright=6), t0, .16)
    if bar * 4 >= 12:
        for m in CH[c]:
            put(wet, choir(m + 12, at(d) + .3, a=.5, r=.6, voices=4), t0, .22)

# 3) the excuses: orchestral hits on the beat (also on any extra hit times)
for t in HITS:
    c = chord_at(t / B)
    for m in CH[c]:
        put(wet, brass(m, 1.2), t, .22)
        put(wet, strings(m + 12, .9, a=.01, r=.5), t, .2)
    put(wet, timp(ROOT[c] - 12, 1.0), t)

# 4) the break: beat drops out, choir rises alone into the drop
for i, m in enumerate((57, 60, 64, 67, 69, 72)):
    put(wet, choir(m, at(DROP - BREAK) - i * .25 + .2, a=1.2, r=.3, voices=4), at(BREAK) + i * .25, .3)
n = int(at(DROP - BREAK) * SR); tt = np.arange(n) / SR
riser = hp(rng.standard_normal(n), 2) * (tt / tt[-1]) ** 3 * .25
put(wet, riser, at(BREAK))
for k in range(8):  # timpani roll into the drop
    put(wet, timp(33, .35 + k * .08), at(DROP - 2) + k * B / 4)

# 5) the drop: full choir, strings, brass, house beat
put(wet, timp(33, 1.4), at(DROP))
for bar in range(DROP // 4, END // 4 + 1):
    t0 = at(bar * 4); d = min(4, END - bar * 4)
    if d <= 0:
        continue
    c = bar % 4
    for m in CH[c]:
        put(wet, choir(m + 12, at(d) + .3, a=.15, r=.5), t0, .38)
        put(wet, strings(m, at(d) + .2, a=.08, r=.4), t0, .25)
    for k in range(int(d * 2)):
        put(wet, spicc(CH[c][k % 3] + 24), t0 + k * B / 2, .26)
    put(wet, brass(CH[c][0], at(2)), t0, .2)

# drums and bass (dry)
for beat in range(BEAT_IN, END):
    if BREAK <= beat < DROP:
        continue
    g = .55 if beat < 8 else 1.0
    put(dry, kick(g), at(beat), .95)
    i = int(at(beat) * SR); w = int(.28 * SR)
    duck[i:i + w] = np.minimum(duck[i:i + w], .35 + .65 * np.linspace(0, 1, w) ** 1.5)
    if beat >= 8:
        put(dry, hat(True), at(beat + .5), .9)
        put(dry, hat(), at(beat + .25), .5); put(dry, hat(), at(beat + .75), .5)
    if beat >= 12 and beat % 2 == 1:
        put(dry, clap(), at(beat), .7)
    c = chord_at(beat)
    if beat >= 8:  # deep house bass: off-beat and a pickup
        put(dry, sub(ROOT[c] - 12, B * .45), at(beat + .5), .55)
        if beat % 4 == 3:
            put(dry, sub(ROOT[c], B * .2), at(beat + .75), .3)

# 6) the end card: one big hit and a long choir chord
put(wet, timp(33, 1.5), at(END)); put(dry, kick(1.2), at(END))
for m in (45, 57, 64, 69, 72, 76):
    put(wet, choir(m, T - at(END) + 1.5, a=.05, r=1.6), at(END), .32)
    put(wet, brass(m, 2.4), at(END), .12)

# ---------- hall reverb on the orchestra ----------
ir_n = int(2.2 * SR); ti = np.arange(ir_n) / SR
ir = rng.standard_normal(ir_n) * np.exp(-ti / .55)
ir[:int(.02 * SR)] = 0; ir[0] = 1.0
ir = np.convolve(ir, np.ones(30) / 30, 'same')  # soften the tail
L = 1 << int(np.ceil(np.log2(N + ir_n)))
hall = np.fft.irfft(np.fft.rfft(wet, L) * np.fft.rfft(ir, L), L)[:N]
hall /= np.max(np.abs(hall)) + 1e-9
orch = (wet / (np.max(np.abs(wet)) + 1e-9)) * .55 + hall * .55
mix = orch * duck * 1.05 + dry / (np.max(np.abs(dry)) + 1e-9) * .6

end_i = int(T * SR); fo = int(.9 * SR)
mix[end_i - fo:end_i] *= np.linspace(1, 0, fo) ** 1.5
mix = mix[:end_i + 1]
mix = np.tanh(mix * 1.25)
mix /= np.max(np.abs(mix)) + 1e-9
mix *= .89
d = int(.012 * SR)
right = np.concatenate([np.zeros(d), mix[:-d]]) * .85 + mix * .15
st = np.stack([mix, right], 1)
with wave.open(OUT, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype('<i2').tobytes())
print('music2', T)
