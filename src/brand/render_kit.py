import os, re
from playwright.sync_api import sync_playwright
K = '/home/claude/brand/kit'

def sized(svg, w, h=None):
    style = f'display:block;width:{w}px;' + (f'height:{h}px' if h else 'height:auto')
    return svg.replace('<svg ', f'<svg style="{style}" ', 1)

def page(pg, html, w, h, path, transparent=False):
    pg.set_viewport_size({'width': w, 'height': h})
    pg.set_content(f'<html><body style="margin:0;background:transparent">{html}</body></html>')
    pg.screenshot(path=path, omit_background=transparent)

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    for f in ['noorsync-logo-dark.svg', 'noorsync-logo-light.svg', 'noorsync-icon.svg', 'noorsync-mark-dark.svg', 'noorsync-mark-light.svg']:
        svg = open(f'{K}/{f}').read()
        vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg); w, h = float(vb.group(1)), float(vb.group(2))
        sc = 1200 / w if 'logo' in f else 1024 / w
        W, H = round(w * sc), round(h * sc)
        page(pg, sized(svg, W, H), W, H, f'{K}/{f[:-4]}.png', transparent=True)
    # profile picture
    icon = open(f'{K}/noorsync-icon.svg').read()
    page(pg, sized(icon, 800, 800), 800, 800, f'{K}/noorsync-profile-800.png')
    # social banner (LinkedIn size)
    logo = open(f'{K}/noorsync-logo-dark.svg').read()
    banner = f'''<div style="width:1584px;height:396px;box-sizing:border-box;padding:0 110px;display:flex;align-items:center;justify-content:space-between;
      background:radial-gradient(circle at 85% 0%,rgba(139,92,246,.35),transparent 50%),radial-gradient(circle at 10% 100%,rgba(34,211,238,.22),transparent 45%),#070B18">
      {sized(logo, 520)}
      <div style="text-align:right;font-family:Inter,Arial,sans-serif">
        <div style="font-weight:600;font-size:40px;line-height:1.2;color:#E7EEF8">Intelligent software,</div>
        <div style="font-weight:600;font-size:40px;line-height:1.2;background:linear-gradient(90deg,#22D3EE,#A78BFA);-webkit-background-clip:text;background-clip:text;color:transparent">engineered to be trusted.</div>
        <div style="margin-top:16px;font-weight:500;font-size:19px;letter-spacing:.18em;color:#9FB0C6">AI · SOFTWARE ENGINEERING · ASSURANCE</div>
      </div></div>'''
    page(pg, banner, 1584, 396, f'{K}/noorsync-banner-1584x396.png')
    # brand sheet preview
    light = open(f'{K}/noorsync-logo-light.svg').read()
    sheet = f'''<div style="width:1200px;font-family:Inter,Arial,sans-serif;background:#fff">
      <div style="display:flex"><div style="flex:1;background:#070B18;padding:60px;display:flex;justify-content:center">{sized(logo, 420)}</div>
      <div style="flex:1;background:#fff;padding:60px;display:flex;justify-content:center;border-bottom:1px solid #e5e7eb">{sized(light, 420)}</div></div>
      <div style="display:flex;gap:0">{"".join(f'<div style="flex:1;height:140px;background:{c};display:flex;align-items:flex-end;padding:14px;color:{fg};font-size:14px;font-weight:600">{n}<br>{c}</div>' for n,c,fg in [("Midnight","#070B18","#fff"),("Cyan","#22D3EE","#070B18"),("Violet","#A78BFA","#070B18"),("Deep Teal","#0E7490","#fff"),("Deep Violet","#6D28D9","#fff"),("Muted","#9FB0C6","#070B18")])}</div></div>'''
    page(pg, sheet, 1200, 400, f'{K}/brand-sheet.png')
    b.close()
print(sorted(os.listdir(K)))
