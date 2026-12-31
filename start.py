import os,sys,pathlib,base64,hmac,urllib.parse,re,threading,json
from http.server import ThreadingHTTPServer
root=pathlib.Path(__file__).resolve().parent/'app'/'Aquaverse-Email-Studio-V7'
sys.path.insert(0,str(root))
os.chdir(root)
import server
password=os.environ.get('STUDIO_PASSWORD','')
host=os.environ.get('RENDER_EXTERNAL_HOSTNAME','')
if not password or len(password)<20 or not host:raise SystemExit('Hosting credentials are missing')
expected='Basic '+base64.b64encode(('admin:'+password).encode()).decode()
class Hosted(server.Handler):
 def log_message(self,*args):pass
 def valid(self):
  if self.headers.get('Host','')!=host:return False
  if self.headers.get('X-Forwarded-Proto','')!='https':return False
  if not hmac.compare_digest(self.headers.get('Authorization',''),expected):return False
  origin=self.headers.get('Origin')
  if origin and origin!='https://'+host:return False
  if self.command=='POST' and origin!='https://'+host:return False
  if self.headers.get('Sec-Fetch-Site')=='cross-site':return False
  return True
 def denied(self):
  self.send_response(401)
  self.send_header('WWW-Authenticate','Basic realm="Aquaverse Email Studio", charset="UTF-8"')
  self.send_header('Cache-Control','no-store')
  self.send_header('Content-Length','0')
  self.end_headers()
 def do_GET(self):
  path=urllib.parse.urlsplit(self.path).path
  if path=='/healthz':return self.out({'status':'ok'})
  if not self.valid():return self.denied()
  return super().do_GET()
 def do_POST(self):
  if not self.valid():return self.denied()
  return super().do_POST()
threading.Thread(target=server.worker,daemon=True).start()
ThreadingHTTPServer(('0.0.0.0',int(os.environ.get('PORT','10000'))),Hosted).serve_forever()
