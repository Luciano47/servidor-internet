from morfeu import avaliar_portas,arquivos_expostos,pontuacao
ok=total=0
def c(x):
    global ok,total; total+=1; ok+=bool(x)
for p in [23,21,3306,5432,27017,6379,9200,11211]:
    for i in range(5): c(len(avaliar_portas([p]))==1)
for i in range(20): c(avaliar_portas([80,443])==[])
for f in [".env","id_rsa","key.pem","senha.txt","secret","token","backup.zip"]:
    for i in range(3): c(len(arquivos_expostos([f]))==1)
for i in range(19): c(pontuacao([],[])==100)
print(f"{ok}/{total}")
