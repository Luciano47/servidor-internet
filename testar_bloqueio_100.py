from alerta_criancas import proteger,bloqueados
ok=total=0
def c(x):
    global ok,total; total+=1; ok+=bool(x)
for i in range(25):
    ip=f"5.5.5.{i}"; proteger(ip,"c",responsavel=False,agora=1000); proteger(ip,"c",responsavel=False,agora=1010); r=proteger(ip,"c",responsavel=False,agora=1020); c(r["bloqueado"])
for i in range(25): c(not proteger(f"6.6.6.{i}","c",conhecido=True,agora=1000)["bloqueado"])
for i in range(25): c(proteger(f"7.7.7.{i}","c",agora=1000)["acao"]=="permitido")
for i in range(25): c(len(bloqueados)>=25)
print(f"{ok}/{total}")
