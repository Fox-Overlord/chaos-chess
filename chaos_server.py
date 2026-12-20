from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from threading import Lock
from pathlib import Path
import json, secrets, time, os

ROOT=Path(__file__).resolve().parent
INITIAL=list('rnbqkbnrpppppppp................................PPPPPPPPRNBQKBNR')
rooms={}; lock=Lock()
def reply(h,code,obj):
    data=json.dumps(obj).encode();h.send_response(code);h.send_header('Content-Type','application/json');h.send_header('Content-Length',str(len(data)));h.send_header('Cache-Control','no-store');h.end_headers();h.wfile.write(data)
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path=='/':
            data=(ROOT/'chaos_online.html').read_bytes();self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data);return
        if self.path.startswith('/api/room/'):
            room=self.path.split('/')[-1].upper()
            with lock:
                r=rooms.get(room)
                result={'board':r['board'],'version':r['version'],'winner':r['winner']} if r else None
            return reply(self,200,result) if result else reply(self,404,{'error':'Room not found'})
        reply(self,404,{'error':'Not found'})
    def do_POST(self):
        try:
            size=int(self.headers.get('Content-Length','0'))
            if size>4096: return reply(self,413,{'error':'Request too large'})
            data=json.loads(self.rfile.read(size)) if size else {}
            with lock:
                if self.path=='/api/create':
                    room=secrets.token_hex(3).upper()
                    while room in rooms:room=secrets.token_hex(3).upper()
                    rooms[room]={'board':INITIAL.copy(),'version':0,'winner':None,'updated':time.time()}
                    return reply(self,200,{'room':room})
                room=str(data.get('room','')).upper();r=rooms.get(room)
                if not r:return reply(self,404,{'error':'Room not found'})
                if self.path=='/api/reset':
                    r.update(board=INITIAL.copy(),winner=None,updated=time.time());r['version']+=1
                elif self.path=='/api/move':
                    a,b=data.get('from'),data.get('to')
                    if not isinstance(a,int) or isinstance(a,bool) or not isinstance(b,int) or isinstance(b,bool) or not(0<=a<64 and 0<=b<64) or a==b:return reply(self,400,{'error':'Invalid move'})
                    if r['winner']:return reply(self,409,{'error':'Game over. Reset to play again.'})
                    piece=r['board'][a]
                    if piece=='.':return reply(self,409,{'error':'Piece already moved. Try again.'})
                    target=r['board'][b];r['board'][b]=piece;r['board'][a]='.'
                    if target in ('k','K'):r['winner']='White' if piece.isupper() else 'Black'
                    r['version']+=1;r['updated']=time.time()
                else:return reply(self,404,{'error':'Not found'})
                return reply(self,200,{'board':r['board'],'version':r['version'],'winner':r['winner']})
        except (ValueError,TypeError,json.JSONDecodeError):reply(self,400,{'error':'Invalid request'})
    def log_message(self,*args):pass
if __name__=='__main__':
    port=int(os.environ.get('PORT','8000'))
    print(f'Chaos Chess running at http://localhost:{port}',flush=True)
    ThreadingHTTPServer(('0.0.0.0',port),Handler).serve_forever()
