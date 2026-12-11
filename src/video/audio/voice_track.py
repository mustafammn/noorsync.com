import json, numpy as np, soundfile as sf
from scipy.signal import resample_poly
T = json.load(open('timeline.json')); SR = 48000
out = np.zeros(int((T['dur']+0.5)*SR))
for l in T['lines']:
    a, sr = sf.read(f"l{l['i']:02d}.wav")
    a = resample_poly(a, SR, sr)
    s = int(l['start']*SR); out[s:s+len(a)] += a
out = out / np.max(np.abs(out)) * 0.89
sf.write('voice.wav', out, SR, subtype='PCM_24'); print('voice', len(out)/SR)
