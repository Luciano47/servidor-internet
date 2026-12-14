from morfeu import avaliar_portas,arquivos_expostos,pontuacao
from protecao_criancas import permitido
from bloqueio_bets import permitir
from protecao_vazamento import bloqueado,mascarar
ok=total=0
def c(x):
    global ok,total; total+=1; ok+=bool(x)
for i in range(200): c(pontuacao([],[])==100)
for i in range(200): c(not permitir(f"/bet/{i}")[0])
for i in range(200): c(permitido(f"/educacao/{i}")[0])
for i in range(200): c(bloqueado("/.env"))
for i in range(200): c("@" not in mascarar(f"a{i}@b.com"))
print(f"{ok}/{total}")
