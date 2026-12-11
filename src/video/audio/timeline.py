import json
L = json.load(open('v2/lines.json'))
t = 0.7; scenes = []
for l in L:
    t += l['gap']
    if not scenes or scenes[-1]['name'] != l['scene']:
        st = 0.0 if not scenes else round(t - min(l['gap'], .4) * .6, 3)
        if scenes: scenes[-1]['end'] = st
        scenes.append({'name': l['scene'], 'start': st})
    l['start'] = round(t, 3); t += l['dur']
scenes[-1]['end'] = round(t + 2.6, 3)
json.dump({'lines': L, 'scenes': scenes, 'dur': scenes[-1]['end']}, open('v2/timeline.json', 'w'), indent=1)
for s in scenes: print(s['name'], s['start'], s['end'])
print('DUR', scenes[-1]['end'])
