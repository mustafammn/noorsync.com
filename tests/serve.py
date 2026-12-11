import http.server, os, sys
ROOT=sys.argv[1]
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=ROOT,**k)
    def log_message(s,*a): pass
    def send_head(s):
        p=s.path.split('?')[0].split('#')[0]
        fp=os.path.join(ROOT,p.lstrip('/'))
        if not os.path.exists(fp) and os.path.exists(fp+'.html'): s.path=p+'.html'
        elif not os.path.exists(fp):
            s.send_response(404); s.send_header('Content-Type','text/html'); b=open(os.path.join(ROOT,'404.html'),'rb').read()
            s.send_header('Content-Length',len(b)); s.end_headers(); s.wfile.write(b); return None
        return super().send_head()
http.server.ThreadingHTTPServer(('127.0.0.1',8766),H).serve_forever()
