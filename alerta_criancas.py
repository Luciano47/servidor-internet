"""Alerta: estranho observando conta de criança."""
import collections,time
visitas=collections.defaultdict(list)
def observar(ip,conta_crianca,conhecido=False,agora=None):
    agora=agora or time.time(); visitas[(ip,conta_crianca)].append(agora)
    recentes=[t for t in visitas[(ip,conta_crianca)] if agora-t<300]
    suspeito=(not conhecido) and len(recentes)>=3
    return {"alerta":suspeito,"ip":ip,"conta":conta_crianca,"visitas_5min":len(recentes),
            "mensagem":"ALERTA responsável: pessoa desconhecida observando a conta da criança" if suspeito else "ok"}
bloqueados=set()
def proteger(ip,conta,conhecido=False,responsavel=True,agora=None):
    r=observar(ip,conta,conhecido,agora)
    if r["alerta"] and not responsavel:
        bloqueados.add(ip); r["acao"]="IP bloqueado e removido do acesso à criança"
    elif r["alerta"]:
        r["acao"]="alerta ao responsável"
    else:
        r["acao"]="permitido"
    r["bloqueado"]=ip in bloqueados
    return r
