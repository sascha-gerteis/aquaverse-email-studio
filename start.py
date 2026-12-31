import os, sys, pathlib, hmac, hashlib, urllib.parse, threading, json
from http.cookies import SimpleCookie
from http.server import ThreadingHTTPServer
root = pathlib.Path(__file__).resolve().parent / 'app' / 'Aquaverse-Email-Studio-V7'
sys.path.insert(0, str(root))
os.chdir(root)
import server
secret = os.environ.get('STUDIO_PASSWORD', '')
host = os.environ.get('RENDER_EXTERNAL_HOSTNAME', '')
if len(secret) < 20 or not host:
    raise SystemExit('Hosting credentials are missing')
origin = 'https://' + host
cookie_name = '__Host-aq_studio'
cookie_value = hmac.new(secret.encode(), b'aquaverse-studio-session-v2', hashlib.sha256).hexdigest()
access_page = b'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="referrer" content="no-referrer"><title>Aquaverse Email Studio</title><style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#f4f7fb;color:#163152;font:16px system-ui,sans-serif}main{width:min(360px,85vw);background:white;border:1px solid #dde5ef;border-radius:16px;padding:32px;box-shadow:0 8px 36px #1631520d}small{font-weight:700;letter-spacing:2px;color:#246bda}h1{font-size:24px;margin:12px 0}p{line-height:1.55;color:#58687a}</style><main><small>AQUAVERSE</small><h1>Email Studio</h1><p id="message">Open your private access link to launch the studio. No username or password required.</p></main><script>(async()=>{const token=new URLSearchParams(location.hash.slice(1)).get('access');if(!token)return;history.replaceState(null,'',location.pathname);const m=document.getElementById('message');m.textContent='Opening Email Studio...';try{const r=await fetch('/access',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token}),credentials:'same-origin'});if(!r.ok)throw new Error();location.replace('/')}catch(e){m.textContent='The access link could not be opened. Reopen the original private link.'}})()</script></html>'''
class Hosted(server.Handler):
    def log_message(self, *args):
        pass
    def end_headers(self):
        self.send_header('Referrer-Policy', 'no-referrer')
        super().end_headers()
    def valid(self):
        try:
            cookies = SimpleCookie(self.headers.get('Cookie', ''))
            actual = cookies[cookie_name].value if cookie_name in cookies else ''
            if not hmac.compare_digest(actual, cookie_value):
                return False
        except Exception:
            return False
        request_origin = self.headers.get('Origin')
        if request_origin and request_origin != origin:
            return False
        if self.command == 'POST' and request_origin != origin:
            return False
        return True
    def do_GET(self):
        path = urllib.parse.urlsplit(self.path).path
        if path == '/healthz':
            return self.out({'status': 'ok'})
        if path == '/access' or (path == '/' and not self.valid()):
            return self.out(access_page, kind='text/html; charset=utf-8')
        if not self.valid():
            return self.out({'error': 'Open your private access link first.'}, 403)
        return super().do_GET()
    def do_POST(self):
        path = urllib.parse.urlsplit(self.path).path
        if path == '/access':
            if self.headers.get('Origin') != origin:
                return self.out({'error': 'Invalid origin'}, 403)
            try:
                n = int(self.headers.get('Content-Length', '0'))
                if not 0 < n < 1024:
                    raise ValueError()
                token = json.loads(self.rfile.read(n)).get('token', '')
                if not isinstance(token, str) or not hmac.compare_digest(token, secret):
                    raise ValueError()
            except (ValueError, TypeError, AttributeError):
                return self.out({'error': 'Invalid access link'}, 403)
            raw = b'{"ok":true}'
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(raw)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Set-Cookie', f'{cookie_name}={cookie_value}; Path=/; Secure; HttpOnly; SameSite=Strict; Max-Age=2592000')
            self.end_headers()
            self.wfile.write(raw)
            return
        if not self.valid():
            return self.out({'error': 'Open your private access link first.'}, 403)
        return super().do_POST()
threading.Thread(target=server.worker, daemon=True).start()
ThreadingHTTPServer(('0.0.0.0', int(os.environ.get('PORT', '10000'))), Hosted).serve_forever()
