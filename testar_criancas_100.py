from protecao_criancas import permitido,alerta
ok=total=0
def c(x):
    global ok,total; total+=1; ok+=bool(x)
for i in range(25): c(permitido(f"/educacao/{i}")[0])
for b in ["adulto","porn","aposta","casino","violencia","droga","alcool","namoro","chat-estranho"]:
    for i in range(5): c(not permitido(f"/{b}/{i}")[0])
for h in [22,23,0,1,2,3,4,5,22,23,0,5,22,1,3]: c(not permitido("/educacao",h)[0])
for h in [6,7,8,9,10,11,12,13,14,15]: c(permitido("/educacao",h)[0])
for i in range(5): c(alerta("/adulto") is not None)
print(f"{ok}/{total}")
