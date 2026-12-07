import os,json,urllib.request,urllib.error
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
os.chdir(Path(__file__).parent)
class Handler(SimpleHTTPRequestHandler):
 def do_POST(self):
  try:
   n=int(self.headers.get('Content-Length','0'))
   if not 0<n<15000000: raise ValueError('Invalid request size')
   data=self.rfile.read(n); key=os.environ.get('GROQ_API_KEY')
   if not key: raise ValueError('Set GROQ_API_KEY on server')
   headers={'Authorization':'Bearer '+key}
   if self.path=='/api/chat':
    j=json.loads(data); data=json.dumps({'model':os.getenv('CHAT_MODEL','llama-3.3-70b-versatile'),'messages':j['messages'],'max_tokens':2200}).encode(); headers['Content-Type']='application/json'; path='chat/completions'
   elif self.path=='/api/transcribe':
    headers['Content-Type']=self.headers['Content-Type']; path='audio/transcriptions'
   else: raise ValueError('Unknown endpoint')
   req=urllib.request.Request('https://api.groq.com/openai/v1/'+path,data=data,headers=headers)
   with urllib.request.urlopen(req,timeout=60) as r: out=r.read()
   self.send_response(200)
  except Exception as e:
   self.send_response(502); out=json.dumps({'error':str(e)}).encode()
  self.send_header('Content-Type','application/json'); self.end_headers(); self.wfile.write(out)
if __name__=='__main__': ThreadingHTTPServer(('127.0.0.1',8000),Handler).serve_forever()
