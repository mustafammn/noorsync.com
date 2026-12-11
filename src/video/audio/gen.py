import soundfile as sf, json, numpy as np
from kokoro_onnx import Kokoro
from script import LINES
k = Kokoro("kokoro.onnx", "voices.bin")
V = {"F": "af_heart", "M": "am_michael"}
out = []
for i, (scene, v, text) in enumerate(LINES):
    a, sr = k.create(text, voice=V[v], speed=0.92, lang="en-us")
    # trim silence
    thr = 0.01; idx = np.where(np.abs(a) > thr)[0]
    a = a[max(0, idx[0]-int(.03*sr)): idx[-1]+int(.12*sr)]
    sf.write(f"l{i:02d}.wav", a, sr)
    out.append({"i": i, "scene": scene, "voice": v, "text": text, "dur": round(len(a)/sr, 3), "sr": sr})
    print(i, v, round(len(a)/sr, 2), text[:40], flush=True)
json.dump(out, open("lines.json", "w"), indent=1)
