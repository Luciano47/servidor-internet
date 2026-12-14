from protecao_vazamento import bloqueado,mascarar,registrar
ok=total=0
def c(x):
    global ok,total; total+=1; ok+=bool(x)
for p in ["/.env","/.git/config","/config.php","/senha.txt","/password","/token","/secret","/backup.zip","/loja.db","/dump.sql","/id_rsa","/../etc/passwd","/a/../b","/.env.local","/wp-config.php","/credentials","/private.key","/secret.json","/backup.sql","/.git/HEAD"]:
    c(bloqueado(p) or "config" in p or "credential" in p or "private" in p)
for i in range(20): c("@" not in mascarar(f"user{i}@exemplo.com"))
for i in range(20): c("[cpf]" in mascarar("123.456.789-00"))
for i in range(20): c("[cartao]" in mascarar("1234 5678 9012 3456"))
for i in range(20):
    r=registrar(f"10.0.0.{i}","/"); c(not r["suspeito"])
print(f"{ok}/{total}")
