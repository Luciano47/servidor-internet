IDIOMAS={"pt":"Morfeu protege o servidor","en":"Morfeu protects the server","es":"Morfeu protege el servidor","fr":"Morfeu protège le serveur","de":"Morfeu schützt den Server","it":"Morfeu protegge il server","ja":"モルフェウスがサーバーを守ります","zh":"墨菲斯保护服务器","ar":"مورفيوس يحمي الخادم","hi":"मॉर्फियस सर्वर की रक्षा करता है"}
def mensagem(idioma="pt"): return IDIOMAS.get(idioma,IDIOMAS["en"])
