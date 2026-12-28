# Site da clínica fictícia Vida Plena. Uso exclusivo em laboratório.
import hmac
import os
import sqlite3
import time
from urllib.parse import quote

from flask import Flask, redirect, render_template, request, session

app = Flask(__name__, template_folder="templates")
app.secret_key = os.urandom(32)
app.config["SESSION_COOKIE_NAME"] = os.environ["NOME_COOKIE"]
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

ARQUIVO_BANCO = "/tmp/clinica.db"


def abrir_banco():
    banco = sqlite3.connect(ARQUIVO_BANCO)
    banco.row_factory = sqlite3.Row
    return banco


def criar_banco():
    if os.path.exists(ARQUIVO_BANCO):
        os.remove(ARQUIVO_BANCO)
    banco = abrir_banco()
    banco.execute("CREATE TABLE pacientes (id INTEGER, usuario TEXT, nome TEXT, senha TEXT)")
    banco.execute("CREATE TABLE consultas (id INTEGER, paciente_id INTEGER, data TEXT, medico TEXT, anotacao TEXT)")
    banco.executemany("INSERT INTO pacientes VALUES (?, ?, ?, ?)", [
        (1, "ana", "Ana Exemplo", os.environ["SENHA_ANA"]),
        (2, "bruno", "Bruno Exemplo", os.environ["SENHA_BRUNO"]),
        (3, "clara", "Clara Exemplo", os.environ["SENHA_CLARA"]),
    ])
    banco.executemany("INSERT INTO consultas VALUES (?, ?, ?, ?, ?)", [
        (11, 3, "02/12/2026", "Dra. Modelo", "Retorno para mostrar exames."),
        (12, 1, "03/12/2026", "Dr. Teste", "Dor de cabeça. Beber mais água."),
        (13, 2, "04/12/2026", "Dra. Modelo", "Ansiedade. Início de tratamento."),
        (14, 3, "07/12/2026", "Dr. Teste", "Exame de rotina, tudo normal."),
        (15, 1, "09/12/2026", "Dra. Modelo", "Retorno. Dor de cabeça melhorou."),
    ])
    banco.commit()
    banco.close()


@app.route("/")
def inicio():
    if "paciente_id" not in session:
        return render_template("login.html", erro=None)
    banco = abrir_banco()
    consultas = banco.execute(
        "SELECT * FROM consultas WHERE paciente_id = ?", (session["paciente_id"],)
    ).fetchall()
    banco.close()
    return render_template("lista.html", nome=session["nome"], consultas=consultas)


@app.route("/login", methods=["POST"])
def login():
    banco = abrir_banco()
    paciente = banco.execute(
        "SELECT * FROM pacientes WHERE usuario = ?", (request.form.get("usuario", ""),)
    ).fetchone()
    banco.close()
    senha = request.form.get("senha", "")
    if paciente is None or not hmac.compare_digest(paciente["senha"].encode(), senha.encode()):
        return render_template("login.html", erro="Usuário ou senha incorretos."), 401
    session["paciente_id"] = paciente["id"]
    session["nome"] = paciente["nome"]
    return redirect("/")


@app.route("/sair", methods=["POST"])
def sair():
    session.clear()
    return redirect("/")


@app.route("/consultas/<int:numero>")
def ver_consulta(numero):
    if "paciente_id" not in session:
        return "Faça login", 401
    banco = abrir_banco()
    consulta = banco.execute(
        "SELECT * FROM consultas WHERE id = ? AND paciente_id = ?",
        (numero, session["paciente_id"]),
    ).fetchone()
    banco.close()
    if consulta is None:
        return "Consulta não encontrada", 404
    return render_template("consulta.html", consulta=consulta)


@app.after_request
def registrar(resposta):
    hora = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    paciente = session.get("paciente_id", "-")
    print(f"{hora} ip={request.remote_addr} paciente={paciente} "
          f"{request.method} {quote(request.path)} {resposta.status_code}", flush=True)
    return resposta


if __name__ == "__main__":
    criar_banco()
    app.run(host="0.0.0.0", port=5000, debug=False)
