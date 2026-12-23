"""128 BPM instrumental for the OOS film. Upbeat house feel: build, drop, lead hook, big end hit.
Run: python3 music.py SECONDS OUT.wav "cut,cut,..."   (cuts in seconds get a whoosh)"""
import sys, wave
import numpy as np

SR = 44100
BPM = 128
B = 60 / BPM
T = float(sys.argv[1]) if len(sys.argv) > 1 else 20.0
OUT = sys.argv[2] if len(sys.argv) > 2 else 'music.wav'
CUTS = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 and sys.argv[3] else []
EX, DROP, HOW, END = 4 * B, 13 * B, 33 * B, 37 * B
N = int(SR * (T + .5))
mix = np.zeros(N)
side = np.ones(N)
rng = np.random.default_rng(3)


def add(sig, t, g=1.0):
    i = int(t * SR)
    if i >= N or i < 0:
        return
    j = min(N, i + len(sig))
    mix[i:j] += sig[:j - i] * g


def env(n, a=.002, d=.2):
    t = np.arange(n) / SR
    e = np.exp(-t / d)
    ai = int(a * SR)
    if ai:
        e[:ai] *= np.linspace(0, 1, ai)
    return e


def hp(x, k=1):
    for _ in range(k):
        x = np.diff(x, prepend=0)
    return x


def kick(g=1.0):
    n = int(.4 * SR); t = np.arange(n) / SR
    f = 48 + 110 * np.exp(-t / .03)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * np.exp(-t / .17) + np.sin(ph * 3) * np.exp(-t / .012) * .2) * g


def clap():
    n = int(.25 * SR); t = np.arange(n) / SR
    nz = hp(rng.standard_normal(n), 2) * .3
    e = np.zeros(n)
    for o in (0, .009, .018):
        e += np.where(t >= o, np.exp(-(t - o) / .01), 0)
    e += np.exp(-t / .09) * .55
    return nz * e


def snare():
    n = int(.22 * SR); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 1) * np.exp(-t / .06) * .3 + np.sin(2 * np.pi * 200 * t) * np.exp(-t / .04) * .3


def hat(o=False):
    n = int((.22 if o else .05) * SR); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 3) * np.exp(-t / (.07 if o else .012)) * .1


def osc(f, n, kind='saw', det=0.0, voices=1):
    t = np.arange(n) / SR
    out = np.zeros(n)
    spread = np.linspace(-det, det, voices) if voices > 1 else [0]
    for dd in spread:
        ff = f * (1 + dd)
        if kind == 'saw':
            for h in range(1, 12):
                out += np.sin(2 * np.pi * ff * h * t + h) / h * (.88 ** h)
        elif kind == 'sq':
            for h in range(1, 10, 2):
                out += np.sin(2 * np.pi * ff * h * t) / h
        else:
            out += np.sin(2 * np.pi * ff * t)
    return out / max(1, len(spread))


def tone(f, dur, kind='saw', a=.004, d=.3, det=0.0, voices=1):
    n = int(dur * SR)
    return osc(f, n, kind, det, voices) * env(n, a, d)


def nt(m):
    return 440 * 2 ** ((m - 69) / 12)


# i - VI - III - VII in A minor, one chord per bar (4 beats)
CH = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]
BASS = [45, 41, 48, 43]
HOOK = [76, 74, 72, 74, 76, 79, 76, 72]  # lead hook over each bar, 8ths

bars = int(T / (4 * B)) + 2
for bar in range(bars):
    t0 = bar * 4 * B
    ci = bar % 4
    if t0 >= END:
        break
    # pad under everything
    for m in CH[ci]:
        add(tone(nt(m), 4 * B + .2, 'saw', a=.3, d=2.5, det=.006, voices=3), t0, .03 if t0 >= DROP else .045)
    for k in range(16):
        tb = t0 + k * B / 4
        if tb >= END:
            break
        beat = k % 4 == 0
        if tb < EX:  # intro: bright 16th arp only
            m = CH[ci][k % 3] + 24
            add(tone(nt(m), .2, 'sin', d=.08), tb, .13)
            continue
        if tb < DROP:  # build: kick on beats, claps from bar 2, 16th arp, snare roll at the end
            if beat:
                add(kick(.8), tb)
                i = int(tb * SR); dk = 1 - .55 * np.exp(-np.arange(int(.25 * SR)) / SR / .08); j = min(N, i + len(dk)); side[i:j] = np.minimum(side[i:j], dk[:j - i])
            if k in (4, 12):
                add(clap(), tb, .7)
            m = CH[ci][k % 3] + 12 * (2 if k % 2 else 1)
            add(tone(nt(m), .18, 'saw', d=.06), tb, .06)
            if DROP - tb <= 2 * B:  # roll
                add(snare(), tb, .35 + .4 * (1 - (DROP - tb) / (2 * B)))
                add(snare(), tb + B / 8, .3)
            continue
        # drop: four on the floor, offbeat open hats, rolling bass, lead hook
        if beat:
            add(kick(1.0), tb)
            i = int(tb * SR); dk = 1 - .7 * np.exp(-np.arange(int(.3 * SR)) / SR / .09); j = min(N, i + len(dk)); side[i:j] = np.minimum(side[i:j], dk[:j - i])
        if k in (4, 12):
            add(clap(), tb, 1.0)
        if k % 4 == 2:
            add(hat(True), tb, 1.1)
        else:
            add(hat(), tb, .7)
        # offbeat + 16th bass
        if k % 4 in (2, 3):
            add(tone(nt(BASS[ci] + (12 if k % 4 == 3 else 0)), B / 4 * .9, 'sq', a=.002, d=.09), tb, .2)
        # lead hook on 8ths
        if k % 2 == 0 and tb < HOW:
            m = HOOK[(k // 2) % 8] - (0 if ci in (0, 3) else 2)
            add(tone(nt(m), B / 2 * .95, 'saw', a=.003, d=.16, det=.008, voices=3), tb, .085)
        # how-we-work bars: rising stabs on each beat
        if tb >= HOW and beat:
            for m in CH[ci]:
                add(tone(nt(m + 12), .3, 'saw', a=.002, d=.12, det=.01, voices=3), tb, .07)

mix *= side


def riser(t_end, dur, g):
    n = int(dur * SR); t = np.arange(n) / SR
    nz = hp(rng.standard_normal(n), 2)
    sweep = np.sin(2 * np.pi * np.cumsum(300 + 2200 * (t / dur) ** 2) / SR) * .25
    add((nz * .5 + sweep) * (t / dur) ** 2, t_end - dur, g)


riser(DROP, 2 * B * 2, .25)
riser(END, 4 * B, .22)


def impact(t, g=1.0):
    n = int(1.6 * SR); tt = np.arange(n) / SR
    boom = np.sin(2 * np.pi * np.cumsum(38 + 70 * np.exp(-tt / .08)) / SR) * np.exp(-tt / .6)
    add(boom, t, .9 * g); add(clap(), t, .8 * g); add(hp(rng.standard_normal(n), 2) * np.exp(-tt / .35) * .12, t, g)


# drop hit and the end hit + outro chord
impact(DROP, .8)
impact(END, 1.1)
for m in (45, 57, 64, 69, 72, 76):
    add(tone(nt(m), T - END + .4, 'saw', a=.01, d=1.6, det=.006, voices=3), END, .055)
for k in range(8):  # sparkle arp tail
    add(tone(nt([69, 72, 76, 81][k % 4] + 12), .25, 'sin', d=.12), END + .1 + k * B / 2, .1 * (1 - k / 9))


def whoosh(t, dur=.25):
    n = int(dur * SR); tt = np.arange(n) / SR
    e = np.sin(np.pi * tt / dur) ** 2
    add(hp(rng.standard_normal(n), 1) * e * .5, t - dur * .6, .09)


for c in CUTS:
    whoosh(c)

fo = int(.7 * SR)
end_i = int(T * SR)
mix[end_i - fo:end_i] *= np.linspace(1, 0, fo)
mix[end_i:] = 0
mix = np.tanh(mix * 1.4)
mix /= np.max(np.abs(mix)) + 1e-9
mix *= .9
st = np.stack([mix, np.roll(mix, 11)], 1)
with wave.open(OUT, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
print('music', T)
