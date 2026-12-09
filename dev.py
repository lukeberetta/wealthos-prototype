"""Local dev server with auto reload. Run: python3 dev.py  ->  http://127.0.0.1:4321
Serves this folder and refreshes the browser whenever a file here changes."""
import http.server, os, socketserver
ROOT = os.path.dirname(os.path.abspath(__file__))
SNIPPET = b"""<script>(()=>{let v;setInterval(async()=>{try{const r=await fetch('/__v',{cache:'no-store'});const t=await r.text();if(v&&t!==v)location.reload();v=t}catch(e){}},600)})();</script>"""

def stamp():
    return str(max(os.path.getmtime(os.path.join(d, f)) for d, _, fs in os.walk(ROOT) for f in fs))

class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(self, *a): pass
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store'); super().end_headers()
    def do_GET(self):
        path = self.path.split('?')[0].split('#')[0]
        if path == '/__v':
            body = stamp().encode()
        elif path in ('/', '/index.html'):
            body = open(os.path.join(ROOT, 'index.html'), 'rb').read().replace(b'</body>', SNIPPET + b'</body>', 1)
        else:
            return super().do_GET()
        self.send_response(200)
        self.send_header('Content-Type', 'text/plain' if path == '/__v' else 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(body))); self.end_headers(); self.wfile.write(body)

socketserver.ThreadingTCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(('127.0.0.1', 4321), H) as s:
    print('Serving http://127.0.0.1:4321 with auto reload', flush=True); s.serve_forever()
