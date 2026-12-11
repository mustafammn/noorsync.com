import sys, subprocess, os, json
from playwright.sync_api import sync_playwright
TL = json.load(open('timeline.json'))
html = open('luxe.html').read().replace('__TIMELINE__', json.dumps(TL))
open('luxe_built.html', 'w').write(html)
mode = sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch(args=['--disable-gpu-vsync'])
    pg = b.new_page(viewport={'width':1920,'height':1080})
    pg.goto('file:///home/claude/video/luxe_built.html'); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
    if mode == 'stills':
        ts = [float(x) for x in sys.argv[2].split(',')]
        for t in ts:
            pg.evaluate(f"render({t})"); pg.screenshot(path=f'lx_{t}.jpg', type='jpeg', quality=85)
    else:
        fps = 30; DUR = TL['dur']
        cuts = [s['start'] for s in TL['scenes']] + [DUR]
        os.makedirs('parts2', exist_ok=True)
        for si in range(len(cuts)-1):
            n0, n1 = round(cuts[si]*fps), round(cuts[si+1]*fps)
            tmp = f'parts2/s{si}.tmp.mp4'
            ff = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(fps),'-c:v','mjpeg','-i','-',
                '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',str(fps),tmp], stdin=subprocess.PIPE)
            for f in range(n0, n1):
                pg.evaluate(f"render({f/fps})"); ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
            ff.stdin.close()
            if ff.wait()==0: os.replace(tmp, f'parts2/s{si}.mp4')
            print('scene', si, n1-n0, flush=True)
    b.close()
