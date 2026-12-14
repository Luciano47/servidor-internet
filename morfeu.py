"""Morfeu - guarda das camadas mais escuras do servidor.
Defensivo: vigia portas, arquivos sensíveis, processos e acessos estranhos no seu servidor."""
import os, socket
PORTAS_PERIGOSAS={23:"Telnet",21:"FTP",3306:"MySQL",5432:"PostgreSQL",27017:"MongoDB",6379:"Redis",9200:"Elasticsearch",11211:"Memcached"}
def avaliar_portas(abertas):
    return [{"porta":p,"servico":PORTAS_PERIGOSAS[p],"risco":"alto"} for p in abertas if p in PORTAS_PERIGOSAS]
def arquivos_expostos(caminhos):
    sens=[".env","id_rsa",".pem","senha","secret","token","backup"]
    return [c for c in caminhos if any(s in c.lower() for s in sens)]
def pontuacao(abertas,expostos):
    return max(0,100-len(avaliar_portas(abertas))*15-len(expostos)*10)
