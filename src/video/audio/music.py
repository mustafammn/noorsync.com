"""Original cinematic score for the NoorSync intro (procedurally synthesized, royalty-free)."""
import json, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt

T = json.load(open('timeline.json'))
SR = 48000
DUR = T['dur'] + 0.5
N = int(DUR * SR)
rng = np.random.default_rng(7)
t_all = np.arange(N) / SR
S = {s['name']: s for s in T['scenes']}
L = T['lines']

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
L_out = np.zeros(N); R_out = np.zeros(N)

def add(sig, start, gain=1.0, pan=0.0):
    s = int(start * SR)
    if s >= N: return
    sig = sig[:N - s]
    l = np.cos((pan + 1) * np.pi / 4); r = np.sin((pan + 1) * np.pi / 4)
    L_out[s:s + len(sig)] += sig * gain * l * 1.414
    R_out[s:s + len(sig)] += sig * gain * r * 1.414

def env_adsr(n, a, r, sustain_len):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    e[:na] = np.linspace(0, 1, na) ** 2
    rel_start = min(n, na + int(sustain_len * SR))
    e[rel_start:] = np.exp(-np.arange(n - rel_start) / (nr / 5 + 1))
    return e

def pad_note(m, length, detune=0.12, bright=1.0):
    n = int((length + 3) * SR); t = np.arange(n) / SR
    sig = np.zeros(n)
    for d in (-detune, 0, detune):
        f = hz(m + d)
        for h, amp in ((1, 1), (2, .45 * bright), (3, .22 * bright), (4, .12 * bright), (5, .06 * bright)):
            sig += amp * np.sin(2 * np.pi * f * h * t + rng.uniform(0, 6.28))
    sig *= 0.9 + 0.1 * np.sin(2 * np.pi * 0.25 * t)  # slow shimmer
    return sig * env_adsr(n, 1.6, 3.0, length) / 6

def piano(m, vel=1.0):
    n = int(4.5 * SR); t = np.arange(n) / SR
    f = hz(m); sig = np.zeros(n)
    for h in range(1, 9):
        fh = f * h * (1 + 0.0004 * h * h)
        sig += (0.6 ** (h - 1)) * np.sin(2 * np.pi * fh * t) * np.exp(-t * (1.1 + 0.55 * h))
    sig *= np.minimum(1, t / 0.004)
    return sig * vel * 0.5

def pluck(m, vel=1.0):
    n = int(1.4 * SR); t = np.arange(n) / SR
    f = hz(m)
    sig = (np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t) + .12 * np.sin(6 * np.pi * f * t)) * np.exp(-t * 5.5)
    return sig * np.minimum(1, t / 0.003) * vel * 0.32

def sub(m, length):
    n = int((length + 1.5) * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * hz(m) * t) * env_adsr(n, 0.8, 1.5, length) * 0.55

def impact():
    n = int(5 * SR); t = np.arange(n) / SR
    f = 32 + 50 * np.exp(-t * 7)
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.4)
    noise = rng.standard_normal(n) * np.exp(-t * 9)
    noise = sosfilt(butter(2, 900, 'low', fs=SR, output='sos'), noise)
    return boom * 0.95 + noise * 0.35

def riser(length):
    n = int(length * SR); t = np.arange(n) / SR
    noise = rng.standard_normal(n)
    out = np.zeros(n); seg = SR // 10
    for i in range(0, n, seg):  # sweeping band
        fc = 300 + 5000 * (i / n) ** 2
        sos = butter(2, [fc * .7, min(fc * 1.4, 20000)], 'band', fs=SR, output='sos')
        out[i:i + seg] = sosfilt(sos, noise[i:i + seg])
    return out * (t / length) ** 2.2 * 0.5

def shimmer(m, length):  # airy high sparkle
    n = int((length + 2) * SR); t = np.arange(n) / SR
    sig = sum(np.sin(2 * np.pi * hz(m + o) * t + rng.uniform(0, 6)) * (0.5 + 0.5 * np.sin(2 * np.pi * (0.3 + k * .17) * t)) for k, o in enumerate((24, 31, 36)))
    return sig * env_adsr(n, 2.0, 2.0, length) * 0.05

# ---- harmony: D major, cinematic vi-IV-I-V ----
BPM = 72; BEAT = 60 / BPM; BAR = 4 * BEAT
CH = [(59, [47, 54, 59, 62, 66]),   # Bm
      (55, [43, 50, 55, 59, 62]),   # G
      (50, [38, 45, 50, 54, 57]),   # D
      (57, [45, 52, 57, 61, 64])]   # A
pillars_t = S['pillars']['start']; cta_t = S['cta']['start']
brand_hit = [l for l in L if l['scene'] == 'brand'][0]['start'] - 0.05
cta_hit = [l for l in L if l['scene'] == 'cta'][0]['start'] - 0.05
end_t = T['dur']

nbars = int(np.ceil((cta_hit) / BAR))
for b in range(nbars):
    t0 = b * BAR
    if t0 >= cta_hit - 0.5: break
    root, notes = CH[b % 4]
    length = min(BAR, cta_hit - t0) + 0.3
    intensity = 0.55 if t0 < brand_hit else (0.8 if t0 < pillars_t else 1.0)
    for i, m in enumerate(notes):
        add(pad_note(m, length, bright=0.6 + 0.4 * intensity), t0, 0.16 * intensity, pan=(-.5 + i * .25))
    if t0 >= brand_hit - 0.1:
        add(sub(root - 24, length), t0, 0.5)
    # piano melody: sparse in intro, fuller later
    mel = [notes[3] + 12, notes[4] + 12, notes[2] + 12, notes[3] + 12]
    if t0 < pillars_t:
        for k, m in enumerate(mel[:2]):
            add(piano(m, 0.8), t0 + k * 2 * BEAT, 0.5, pan=.15)
    else:
        for k, m in enumerate(mel):
            add(piano(m, 0.9), t0 + k * BEAT, 0.42, pan=.15)
    # pulsing arpeggio from pillars on
    if t0 >= pillars_t - 0.1:
        arp = [notes[2] + 12, notes[3] + 12, notes[4] + 12, notes[3] + 12]
        for k in range(8):
            tt = t0 + k * BEAT / 2
            if tt < cta_hit - 0.2:
                add(pluck(arp[k % 4], 0.9 if k % 2 == 0 else 0.6), tt, 0.38, pan=(-.35 if k % 2 else .35))

# shimmer throughout
add(shimmer(62, cta_hit), 0.5, 1.0)
# risers + impacts at the reveals
for hit in (brand_hit, cta_hit):
    add(riser(3.2), hit - 3.2, 0.35)
    add(impact(), hit, 0.9)
# grand final chord (D major, wide) with long tail
fin = [26, 38, 45, 50, 54, 57, 62, 66, 69]
flen = end_t - cta_hit + 0.5
for i, m in enumerate(fin):
    add(pad_note(m, flen - 1.2, bright=1.1), cta_hit, 0.15, pan=(-.6 + i * .15))
for k, m in enumerate([74, 78, 81, 86]):
    add(piano(m, 0.9), cta_hit + 0.15 + k * 0.32, 0.45, pan=.2)
add(shimmer(74, flen - 1), cta_hit, 1.4)

# ---- reverb (stereo, decorrelated, ~3.4s) ----
irn = int(3.4 * SR); it = np.arange(irn) / SR
def ir(seed):
    r = np.random.default_rng(seed).standard_normal(irn) * np.exp(-it * 2.1)
    r = sosfilt(butter(1, 6000, 'low', fs=SR, output='sos'), r); r[:int(.02 * SR)] = 0
    return r / np.sqrt(np.sum(r ** 2))
dryL, dryR = L_out.copy(), R_out.copy()
wetL = fftconvolve(dryL, ir(1))[:N]; wetR = fftconvolve(dryR, ir(2))[:N]
mixL = dryL * 0.62 + wetL * 0.55; mixR = dryR * 0.62 + wetR * 0.55
# gentle high-pass, fade in/out
hp = butter(2, 28, 'high', fs=SR, output='sos')
mixL, mixR = sosfilt(hp, mixL), sosfilt(hp, mixR)
fade = np.ones(N); fi = int(1.2 * SR); fo = int(2.5 * SR)
fade[:fi] = np.linspace(0, 1, fi); end_i = int(end_t * SR)
fade[end_i - fo:end_i] = np.linspace(1, 0, fo) ** 1.5; fade[end_i:] = 0
st = np.stack([mixL * fade, mixR * fade], 1)
st = np.tanh(st / np.max(np.abs(st)) * 1.3) / np.tanh(1.3) * 0.9  # soft glue
sf.write('music.wav', st, SR, subtype='PCM_24')
print('music', round(N / SR, 2), 'brand hit', round(brand_hit, 2), 'cta hit', round(cta_hit, 2))
