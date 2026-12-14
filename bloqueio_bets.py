"""Crianças fora das bets."""
BETS=["bet","bets","aposta","apostas","casino","cassino","tigrinho","roleta","poker","bingo","loteria","odds","bookmaker"]
def eh_bet(url): return any(b in url.lower() for b in BETS)
def permitir(url,crianca=True):
    if crianca and eh_bet(url): return False,"bet bloqueada para crianças"
    return True,"permitido"
