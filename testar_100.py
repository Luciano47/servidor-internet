import sys, os, json, threading, urllib.request, urllib.error
sys.path.insert(0,os.path.dirname(__file__))
from servidor import H, pagina, caminho_seguro
from http.server import ThreadingHTTPServer
srv=ThreadingHTTPServer(("127.0.0.1",0),H); porta=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
ok=0; total=0
def check(cond):
    global ok,total; total+=1; ok+=bool(cond)
def get(p):
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{porta}{p}",timeout=3) as r: return r.status,r.read().decode(),r.headers
    except urllib.error.HTTPError as e: return e.code,e.read().decode(),e.headers
for i in range(30):
    s,b,h=get(f"/?nome=Teste{i}"); check(s==200 and f"Teste{i}" in b)
for i in range(20):
    s,b,h=get("/saude"); check(s==200 and json.loads(b)["status"]=="ok")
for i in range(15):
    s,b,h=get("/api/info"); check(s==200 and "Luciano" in b)
for p in ["/naoexiste","/x","/y/z","/admin","/.env","/config","/backup","/teste123","/a/b/c","/nada"]:
    s,b,h=get(p); check(s==404)
for p in ["/../etc/passwd","/../../etc/passwd","/%2e%2e/etc/passwd","/..%2fetc","/a/../../b"]:
    c=caminho_seguro(p); check(c is None or c.startswith("/home/hatch/workspace/servidor-internet/www"))
for nome in ["<script>alert(1)</script>","<b>x</b>","'; DROP","<img onerror=x>","<svg>"]:
    check("<script>" not in pagina(nome))
for i in range(10):
    s,b,h=get("/"); check(h.get("X-Frame-Options")=="DENY" and h.get("X-Content-Type-Options")=="nosniff")
for i in range(5):
    req=urllib.request.Request(f"http://127.0.0.1:{porta}/",data=b"x=1",method="POST")
    with urllib.request.urlopen(req,timeout=3) as r: check(r.status==200)
print(f"{ok}/{total}"); srv.shutdown(); sys.exit(0 if ok==total==100 else 1)
