import soundfile as sf, json, numpy as np, sys
sys.path.insert(0,'v2')
from kokoro_onnx import Kokoro
from script import LINES
k = Kokoro("kokoro.onnx", "voices.bin")
V = {"F": ("af_heart", 1.06), "M": ("am_fenrir", 1.04)}
out = []
for i, (scene, v, text, gap) in enumerate(LINES):
    voice, sp = V[v]
    a, sr = k.create(text, voice=voice, speed=sp, lang="en-us")
    idx = np.where(np.abs(a) > 0.012)[0]
    a = a[max(0, idx[0]-int(.02*sr)): idx[-1]+int(.08*sr)]
    sf.write(f"v2/l{i:02d}.wav", a, sr)
    out.append({"i": i, "scene": scene, "voice": v, "text": text, "gap": gap, "dur": round(len(a)/sr, 3)})
    print(i, v, round(len(a)/sr, 2), text, flush=True)
json.dump(out, open("v2/lines.json", "w"), indent=1)
