# Confere se o ambiente subiu direito. Não mostra detalhes para não estragar o lab.
import http.cookiejar
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

env = dict(l.split("=", 1) for l in Path(__file__).with_name("clinica.env").read_text().split())
falhas = total = 0


def abrir(nav, url, dados=None):
    corpo = urllib.parse.urlencode(dados).encode() if dados else None
    try:
        with nav.open(url, corpo, timeout=5) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()
    except OSError:
        return 0, ""


def novo():
    return urllib.request.build_opener(urllib.request.ProxyHandler({}),
        urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))


def conferir(certo):
    global falhas, total
    total += 1
    falhas += not certo
    print(f"teste {total}: {'ok' if certo else 'FALHOU'}")


for porta, esperado in ((5000, 200), (5001, 404)):
    site = f"http://127.0.0.1:{porta}"
    conferir(abrir(novo(), site + "/")[0] == 200)
    conferir(abrir(novo(), site + "/consultas/12")[0] == 401)
    conferir(abrir(novo(), site + "/login", {"usuario": "ana", "senha": "errada"})[0] == 401)
    nav = novo()
    s, texto = abrir(nav, site + "/login", {"usuario": "ana", "senha": env["SENHA_ANA"]})
    conferir(s == 200 and "/consultas/12" in texto and "/consultas/13" not in texto)
    conferir(abrir(nav, site + "/consultas/12")[0] == 200)
    conferir(abrir(nav, site + "/consultas/13")[0] == esperado)
    conferir(abrir(nav, site + "/consultas/99")[0] == 404)
print(f"RESULTADO: {total - falhas} de {total}")
