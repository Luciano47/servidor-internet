"""Anti-vazamento: bloqueia arquivos sensíveis, mascara dados, vigia acessos."""
import re, time, collections
SENSIVEIS=[".env",".git","config","senha","password","token","secret","backup",".db",".sql","id_rsa"]
acessos=collections.defaultdict(list)
def bloqueado(path): return any(s in path.lower() for s in SENSIVEIS) or ".." in path
def mascarar(t):
    t=re.sub(r"[\w.-]+@[\w.-]+\.\w+","[email]",t)
    t=re.sub(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b","[cpf]",t)
    t=re.sub(r"\b\d{4}[- ]?\d{4}[- ]?\d{4}[- ]?\d{4}\b","[cartao]",t)
    return t
def registrar(ip,path,agora=None):
    agora=agora or time.time(); acessos[ip].append((agora,path))
    recentes=[a for a in acessos[ip] if agora-a[0]<60]
    return {"ip":ip,"path":mascarar(path),"suspeito":bloqueado(path) or len(recentes)>100,"total_minuto":len(recentes)}
