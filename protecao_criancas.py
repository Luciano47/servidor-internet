"""Proteção de crianças no servidor: filtro, horário, alerta ao responsável."""
BLOQUEADOS=["adulto","porn","aposta","casino","violencia","droga","alcool","namoro","chat-estranho"]
PERMITIDOS=["educacao","escola","jogo-educativo","desenho","musica-infantil","historia"]
def permitido(url,hora=12):
    u=url.lower()
    if any(b in u for b in BLOQUEADOS): return False,"conteúdo bloqueado para crianças"
    if hora>=22 or hora<6: return False,"fora do horário permitido"
    return True,"permitido"
def alerta(url):
    ok,motivo=permitido(url)
    return None if ok else f"ALERTA responsável: tentativa bloqueada ({motivo})"
