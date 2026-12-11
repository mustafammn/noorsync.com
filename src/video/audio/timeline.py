import json
L = json.load(open('lines.json'))
GAP_IN, GAP_LINE, GAP_OUT = 0.9, 0.55, 0.7
t = 0.0; scenes = []; cur = None
for l in L:
    if cur is None or cur['name'] != l['scene']:
        if cur: cur['end'] = round(t + GAP_OUT, 3); t = cur['end']
        cur = {'name': l['scene'], 'start': round(t, 3)}; scenes.append(cur)
        t += GAP_IN + (1.3 if l['scene']=='intro' else 0)
    else:
        t += GAP_LINE
    l['start'] = round(t, 3); t += l['dur']
cur['end'] = round(t + 3.2, 3)
json.dump({'lines': L, 'scenes': scenes, 'dur': cur['end']}, open('timeline.json','w'), indent=1)
for s in scenes: print(s)
print('DUR', cur['end'])
