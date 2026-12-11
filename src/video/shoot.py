import sys, subprocess, os
from playwright.sync_api import sync_playwright
mode = sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width':1920,'height':1080})
    pg.goto('file:///home/claude/video/intro.html'); pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(500)
    if mode == 'stills':
        for t in [3.5, 8.5, 18.5, 25.5, 31, 36]:
            pg.evaluate(f"render({t})")
            pg.screenshot(path=f'still_{t}.jpg', type='jpeg', quality=85)
    else:
        DUR = pg.evaluate("DUR"); fps = 30
        # scene boundaries -> one file per scene
        cuts = [0, 4.6, 9.6, 19.6, 26.6, 31.8, DUR]
        os.makedirs('parts', exist_ok=True)
        for si in range(len(cuts)-1):
            a, bnd = cuts[si], cuts[si+1]
            n0, n1 = round(a*fps), round(bnd*fps)
            tmp = f'parts/s{si}.tmp.mp4'
            ff = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(fps),'-c:v','mjpeg','-i','-',
                                   '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r',str(fps),tmp], stdin=subprocess.PIPE)
            for f in range(n0, n1):
                pg.evaluate(f"render({f/fps})")
                ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
            ff.stdin.close()
            if ff.wait() == 0: os.replace(tmp, f'parts/s{si}.mp4')
            print('scene', si, 'frames', n1-n0, flush=True)
    b.close()
