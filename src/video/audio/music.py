"""Energetic tech score, 124 BPM, original and procedurally synthesized (royalty-free)."""
import json, numpy as np, soundfile as sf
from functools import lru_cache
from scipy.signal import butter, sosfilt, fftconvolve

T = json.load(open('v2/timeline.json'))
SR = 48000; DUR = T['dur'] + 0.3; N = int(DUR * SR)
rng = np.random.default_rng(3)
S = {s['name']: s for s in T['scenes']}; L = T['lines']
BPM = 124; BEAT = 60 / BPM; BAR = 4 * BEAT; S16 = BEAT / 4
OUT = np.zeros((N, 2))
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def add(sig, t0, g=1.0, pan=0.0):
    s = int(t0 * SR)
    if s >= N or s + len(sig) <= 0: return
    if s < 0: sig = sig[-s:]; s = 0
    sig = sig[:N - s]
    l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    if sig.ndim == 1: OUT[s:s + len(sig), 0] += sig * g * l; OUT[s:s + len(sig), 1] += sig * g * r
    else: OUT[s:s + len(sig)] += sig * g
def lp(x, fc, o=2): return sosfilt(butter(o, fc, 'low', fs=SR, output='sos'), x)
def hp(x, fc, o=2): return sosfilt(butter(o, fc, 'high', fs=SR, output='sos'), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)

# ---------- instruments ----------
@lru_cache(None)
def kick():
    n = int(.42 * SR); t = np.arange(n) / SR
    f = 46 + 120 * np.exp(-t * 28); ph = 2 * np.pi * np.cumsum(f) / SR
    k = np.sin(ph) * np.exp(-t * 7.5); k[:int(.003 * SR)] += rng.standard_normal(int(.003 * SR)) * .4
    return np.tanh(k * 2.2) * .9
@lru_cache(None)
def clap():
    n = int(.35 * SR); t = np.arange(n) / SR; x = np.zeros(n); nz = rng.standard_normal(n)
    for d in (0, .011, .022): s = int(d * SR); x[s:] += nz[:n - s] * np.exp(-np.arange(n - s) / SR * 60)
    x += nz * np.exp(-t * 14) * .5
    return bp(x, 900, 4200) * .55
@lru_cache(None)
def hat(open_=False):
    n = int((.22 if open_ else .05) * SR); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 7500) * np.exp(-t * (14 if open_ else 80)) * (.22 if open_ else .17)
@lru_cache(None)
def saw_wave(m, length, nh=28, detune=(0,), bright=1.0):
    n = int(length * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for d in detune:
        f = hz(m + d); k_max = int(min(nh, 16000 / f))
        for k in range(1, k_max + 1): x += np.sin(2 * np.pi * f * k * t + rng.uniform(0, 6.3)) / k * (bright ** (k - 1))
    return x / len(detune)
@lru_cache(None)
def bass(m):
    x = saw_wave(m, BEAT / 2 * .95, nh=20)
    n = len(x); t = np.arange(n) / SR
    x = lp(x, 900) + .6 * np.sin(2 * np.pi * hz(m) * t)
    return np.tanh(x * 1.6) * np.minimum(1, t / .004) * np.exp(-t * 3) * .38
@lru_cache(None)
def pluck(m):
    x = saw_wave(m, .45, nh=24, detune=(-.08, 0, .08), bright=.86)
    n = len(x); t = np.arange(n) / SR
    return lp(x, 5200) * np.exp(-t * 11) * np.minimum(1, t / .002) * .32
@lru_cache(None)
def pad_note(m, length):
    x = saw_wave(m, length, nh=16, detune=(-.15, -.05, .05, .15), bright=.8)
    n = len(x); t = np.arange(n) / SR
    env = np.minimum(1, t / .08) * np.minimum(1, (length - t) / .12)
    return lp(x, 2600) * env * .12
def stab(notes, g=1.0):
    n = int(.6 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for m in notes: x += saw_wave(m, .6, nh=30, detune=(-.1, .1), bright=.9)
    return lp(x, 6000) * np.exp(-t * 6) * g * .18
def riser(length, top=9000):
    n = int(length * SR); t = np.arange(n) / SR; nz = rng.standard_normal(n); x = np.zeros(n); seg = SR // 20
    for i in range(0, n, seg):
        fc = 400 + top * (i / n) ** 2.2; x[i:i + seg] = bp(nz[i:i + seg], fc * .7, min(fc * 1.5, 20000))
    tone = np.sin(2 * np.pi * np.cumsum(200 + 1400 * (t / length) ** 2) / SR) * .25
    return (x + tone) * (t / length) ** 2 * .55
def impact():
    n = int(3.5 * SR); t = np.arange(n) / SR
    boom = np.sin(2 * np.pi * np.cumsum(35 + 60 * np.exp(-t * 9)) / SR) * np.exp(-t * 2)
    crash = hp(rng.standard_normal(n), 4000) * np.exp(-t * 1.6) * .35
    return boom + crash
def sweep_down(length):
    n = int(length * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), 300, 6000) * np.exp(-t * 3) * .3

# ---------- arrangement ----------
PROG = [(57, [57, 60, 64, 69]), (53, [53, 57, 60, 65]), (48, [55, 60, 64, 67]), (55, [55, 59, 62, 67])]  # Am F C G
drop1 = [l for l in L if l['scene'] == 'brand'][0]['start'] - .02   # "With NoorSync, you can!"
glob = S['global']['start']; drop2 = [l for l in L if l['scene'] == 'cta'][0]['start'] - .02
end_hit = [l for l in L if l['scene'] == 'cta'][-1]['start'] + [l for l in L if l['scene'] == 'cta'][-1]['dur'] + .15
pump = np.ones(N)
def section(t0, t1, kick_on=True, full=True, hats16=True, arp=True, bassline=True):
    b = 0; t = t0
    while t < t1 - 1e-3:
        root, ch = PROG[b % 4]
        for q in range(4):
            tb = t + q * BEAT
            if tb >= t1 - 1e-3: break
            if kick_on:
                add(kick(), tb, 1.0)
                s = int(tb * SR); e = min(N, s + int(BEAT * SR)); tt = np.arange(e - s) / SR
                pump[s:e] = np.minimum(pump[s:e], .35 + .65 * np.minimum(1, tt / (BEAT * .55)))
            if full and q in (1, 3): add(clap(), tb, .9, pan=.05)
            add(hat(True), tb + BEAT / 2, .9 if full else .5, pan=.3)
            if hats16:
                for k in (1, 3): add(hat(), tb + k * S16, .8, pan=-.3)
            if bassline:
                add(bass(root - 24), tb + BEAT / 2, 1.0); add(bass(root - 12 if q % 2 else root - 24), tb + BEAT * .75, .55)
            if arp:
                seq = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[3] + 12]
                for k in range(4):
                    add(pluck(seq[(q * 4 + k) % 4] if k % 2 == 0 else seq[(q * 4 + k + 2) % 4]), tb + k * S16, .9 if k == 0 else .6, pan=(.4 if k % 2 else -.4))
        seg = min(BAR, t1 - t)
        for i, m in enumerate(ch): add(pad_note(m, round(seg, 3)), t, 1.0, pan=-.5 + i * .33)
        t += BAR; b += 1

# Intro build (filtered, no clap) then riser into drop 1
section(0.0, drop1 - BAR / 2, kick_on=True, full=False, hats16=False, arp=True, bassline=False)
add(riser(2.2), drop1 - 2.2, .9)
# Drop 1 -> pipe: full groove
add(impact(), drop1, .9); add(stab([69, 72, 76, 81]), drop1, 1.0)
section(drop1, glob, kick_on=True, full=True)
# accent stabs on pipeline words
for l in L:
    if l['scene'] == 'pipe' and l['i'] in (10, 11):
        for j in range(3): add(stab([69, 72, 76] if j < 2 else [71, 74, 79], .7), l['start'] + j * l['dur'] / 3, .8)
# Global breakdown + riser
section(glob, drop2, kick_on=False, full=False, hats16=False, arp=True, bassline=False)
add(riser(drop2 - glob + .2), glob - .2, 1.0)
# Drop 2 (CTA)
add(impact(), drop2, 1.0); add(stab([69, 72, 76, 81, 84]), drop2, 1.1)
section(drop2, end_hit, kick_on=True, full=True)
# Final hit + ring out
add(impact(), end_hit, .9)
fin = np.zeros(int(3 * SR))
for m in (45, 57, 60, 64, 69, 72, 76): fin += np.pad(pad_note(m, 2.9), (0, len(fin) - len(pad_note(m, 2.9))))
add(fin * np.linspace(1, 0, len(fin)) ** 1.5 * 1.6, end_hit)
add(stab([69, 72, 76, 81, 84], 1.2), end_hit, 1.0)

# pump everything except kick/claps already mixed? apply pump softly to whole mix minus transients is complex;
# apply to full mix gently (classic sidechain feel)
mix = OUT * (0.55 + 0.45 * pump)[:, None]
# short room reverb for glue
ir_n = int(1.2 * SR); it = np.arange(ir_n) / SR
irL = rng.standard_normal(ir_n) * np.exp(-it * 5); irR = rng.standard_normal(ir_n) * np.exp(-it * 5)
irL[:int(.012 * SR)] = 0; irR[:int(.012 * SR)] = 0
irL /= np.sqrt((irL ** 2).sum()); irR /= np.sqrt((irR ** 2).sum())
wet = np.stack([fftconvolve(mix[:, 0], irL)[:N], fftconvolve(mix[:, 1], irR)[:N]], 1)
mix = mix + wet * .18
mix[:, 0] = hp(mix[:, 0], 30); mix[:, 1] = hp(mix[:, 1], 30)
fo = int(1.0 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix = np.tanh(mix / np.max(np.abs(mix)) * 1.6) / np.tanh(1.6) * .9
sf.write('v2/music.wav', mix, SR, subtype='PCM_24')
print('music', round(N / SR, 2), 'drop1', round(drop1, 2), 'drop2', round(drop2, 2), 'end', round(end_hit, 2))
