from alerta_criancas import observar
ok=total=0
def c(x):
    global ok,total; total+=1; ok+=bool(x)
for i in range(25): c(not observar(f"1.1.1.{i}",f"crianca{i}",conhecido=True,agora=1000)["alerta"])
for i in range(25): c(not observar(f"2.2.2.{i}",f"crianca{i}",agora=1000)["alerta"])
for i in range(25):
    ip=f"3.3.3.{i}"; observar(ip,"c",agora=1000); observar(ip,"c",agora=1010); c(observar(ip,"c",agora=1020)["alerta"])
for i in range(25):
    r=observar(f"4.4.4.{i}","c",conhecido=True,agora=1000); c(r["mensagem"]=="ok")
print(f"{ok}/{total}")
