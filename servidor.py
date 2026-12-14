#!/usr/bin/env python3
"""Servidor de Internet seguro - HTTP com proteções."""
import html, json, os, re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
BASE=os.path.join(os.path.dirname(__file__),"www")
os.makedirs(BASE,exist_ok=True)
def caminho_seguro(p):
    p=urlparse(p).path
    if ".." in p or "\x00" in p: return None
    full=os.path.normpath(os.path.join(BASE,p.lstrip("/")))
    return full if full.startswith(BASE) else None
def pagina(nome="Luciano"):
    nome=html.escape(nome[:50])
    return f"<!doctype html><html lang=pt-BR><meta charset=utf-8><title>Servidor Luciano</title><h1>Servidor de Internet no ar 🚀</h1><p>Olá, {nome}!</p><p>Segurança computacional • Ciência da computação</p></html>"
class H(BaseHTTPRequestHandler):
    server_version="LucianoServer/1.0"; sys_version=""
    def _send(self,code,body,ctype="text/html; charset=utf-8"):
        b=body.encode() if isinstance(body,str) else body
        self.send_response(code)
        self.send_header("Content-Type",ctype); self.send_header("Content-Length",str(len(b)))
        self.send_header("X-Content-Type-Options","nosniff"); self.send_header("X-Frame-Options","DENY")
        self.send_header("Content-Security-Policy","default-src 'self'")
        self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        u=urlparse(self.path); q=parse_qs(u.query)
        if u.path=="/": return self._send(200,pagina(q.get("nome",["Luciano"])[0]))
        if u.path=="/saude": return self._send(200,json.dumps({"status":"ok"}),"application/json")
        if u.path=="/api/info": return self._send(200,json.dumps({"servidor":"Luciano","versao":"1.0"}),"application/json")
        f=caminho_seguro(self.path)
        if f and os.path.isfile(f):
            return self._send(200,open(f,"rb").read(),"application/octet-stream")
        return self._send(404,"<h1>404</h1>")
    def do_POST(self):
        n=int(self.headers.get("Content-Length",0) or 0)
        if n>10000: return self._send(413,"grande demais")
        self.rfile.read(n); return self._send(200,json.dumps({"recebido":True}),"application/json")
    def log_message(self,*a): pass
if __name__=="__main__":
    porta=int(os.environ.get("PORTA","8080"))
    print(f"Servidor em http://localhost:{porta}")
    ThreadingHTTPServer(("0.0.0.0",porta),H).serve_forever()

# Proteção anti-vazamento e vigia de usuários (registro seguro)
SENSIVEIS={".env","config.php","senha","password","token","secret",".git","backup","loja.db"}
def bloqueado(path):
    p=path.lower()
    return any(s in p for s in SENSIVEIS) or ".." in p
def mascarar(texto):
    import re
    texto=re.sub(r"[\w.-]+@[\w.-]+","[email]",texto)
    texto=re.sub(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b","[cpf]",texto)
    return texto
