from bloqueio_bets import permitir,eh_bet
ok=total=0
def c(x):
    global ok,total; total+=1; ok+=bool(x)
for b in ["bet","bets","aposta","casino","tigrinho","roleta","poker","bingo","loteria","odds"]:
    for i in range(5): c(not permitir(f"/{b}/{i}")[0])
for i in range(25): c(permitir(f"/educacao/{i}")[0])
for i in range(25): c(eh_bet(f"/bet{i}"))
print(f"{ok}/{total}")
