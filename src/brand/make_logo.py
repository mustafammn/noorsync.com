"""Generates the official NoorSync logo files from Space Grotesk outlines (no font needed to display)."""
import json, os
G = json.load(open('glyphs.json'))
OUT = 'kit'; os.makedirs(OUT, exist_ok=True)

BRAND = {
    'midnight': '#070B18', 'surface': '#10182D', 'cyan': '#22D3EE', 'violet': '#A78BFA',
    'deep_teal': '#0E7490', 'deep_violet': '#6D28D9', 'white': '#FFFFFF', 'muted': '#9FB0C6', 'ink': '#1F2937',
}
THEMES = {
    'dark':  {'mark': BRAND['cyan'],      'noor': BRAND['white'],    'g0': BRAND['cyan'],      'g1': BRAND['violet']},
    'light': {'mark': BRAND['deep_teal'], 'noor': BRAND['midnight'], 'g0': BRAND['deep_teal'], 'g1': BRAND['deep_violet']},
}
MARK = ('<circle cx="20" cy="20" r="17" fill="none" stroke="{c}" stroke-width="3"/>'
        '<path d="M12.5 20.5l5.5 5.5 11-12" fill="none" stroke="{c}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>')

from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
_F = TTFont('/home/claude/video/node_modules/@fontsource/space-grotesk/files/space-grotesk-latin-600-normal.woff2')
_GS = _F.getGlyphSet(); _CM = _F.getBestCmap()
def glyphs(items, s, x0, base, text):
    pen = SVGPathPen(_GS, ntos=lambda v: f"{v:.2f}")
    for (x, _), ch in zip(items, text):
        _GS[_CM[ord(ch)]].draw(TransformPen(pen, (s, 0, 0, -s, x0 + x * s, base)))
    return f'<path d="{pen.getCommands()}"/>'

def logo(theme, bg=None):
    t = THEMES[theme]; H = 120; mark = 100; s = 54 / G['cap']; x_text = mark + 26; base = 60 + 27
    sync_x0 = x_text + G['sync'][0][0] * s; W = round(x_text + G['width'] * s + 8)
    bgrect = f'<rect width="{W}" height="{H}" fill="{bg}"/>' if bg else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="NoorSync">
<defs><linearGradient id="ns-g-{theme}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['g0']}"/><stop offset="1" stop-color="{t['g1']}"/></linearGradient></defs>
{bgrect}<g transform="translate(0 10) scale({mark/40})">{MARK.format(c=t['mark'])}</g>
<g fill="{t['noor']}">{glyphs(G['noor'], s, x_text, base, 'Noor')}</g>
<g fill="url(#ns-g-{theme})">{glyphs(G['sync'], s, x_text, base, 'Sync')}</g>
</svg>
''', W, H

def mark(theme, tile=False):
    t = THEMES[theme]
    if tile:
        return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" role="img" aria-label="NoorSync"><rect width="40" height="40" rx="9" fill="{BRAND['midnight']}"/><g transform="translate(5 5) scale(.75)">{MARK.format(c=BRAND['cyan'])}</g></svg>\n'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" role="img" aria-label="NoorSync">{MARK.format(c=t['mark'])}</svg>\n'''

files = {}
for th in ('dark', 'light'):
    svg, W, H = logo(th); files[f'noorsync-logo-{th}.svg'] = svg
    files[f'noorsync-mark-{th}.svg'] = mark(th)
files['noorsync-icon.svg'] = mark('dark', tile=True)
for name, svg in files.items():
    open(os.path.join(OUT, name), 'w').write(svg)
json.dump(BRAND, open(os.path.join(OUT, 'colors.json'), 'w'), indent=2)
print('wrote', list(files))
