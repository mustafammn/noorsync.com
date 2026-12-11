import http.server, os, sys, re
ROOT=sys.argv[1]
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=ROOT,**k)
    def log_message(s,*a): pass
    def do_GET(s):
        p=s.path.split('?')[0].split('#')[0]; fp=os.path.join(ROOT,p.lstrip('/'))
        if os.path.isdir(fp): fp=os.path.join(fp,'index.html')
        elif not os.path.exists(fp) and os.path.exists(fp+'.html'): fp=fp+'.html'
        if not os.path.exists(fp):
            b=open(os.path.join(ROOT,'404.html'),'rb').read(); s.send_response(404); s.send_header('Content-Type','text/html'); s.send_header('Content-Length',len(b)); s.end_headers(); s.wfile.write(b); return
        data=open(fp,'rb').read(); ctype=s.guess_type(fp); rng=s.headers.get('Range')
        m=re.match(r'bytes=(\d*)-(\d*)',rng or '')
        if m:
            a=int(m.group(1) or 0); b=int(m.group(2)) if m.group(2) else len(data)-1; b=min(b,len(data)-1)
            s.send_response(206); s.send_header('Content-Range',f'bytes {a}-{b}/{len(data)}'); chunk=data[a:b+1]
        else:
            s.send_response(200); chunk=data
        s.send_header('Content-Type',ctype); s.send_header('Accept-Ranges','bytes'); s.send_header('Content-Length',len(chunk)); s.end_headers()
        try: s.wfile.write(chunk)
        except BrokenPipeError: pass
http.server.ThreadingHTTPServer(('127.0.0.1',8766),H).serve_forever()
