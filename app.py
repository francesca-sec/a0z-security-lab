
import os
import secrets
import hmac
from datetime import datetime
from pathlib import Path

from flask import (
    Flask, request, session, redirect,
    url_for, jsonify, send_from_directory
)

app = Flask(__name__)

BASE_DIR = Path(__file__).parent
WEB_DIR = BASE_DIR / "ferramentas" / "src"
CAMINHO_LOG = BASE_DIR / "logs" / "eventos.log"

app.secret_key = (
    os.environ.get("FLASK_SECRET_KEY")
    or secrets.token_hex(32)
)

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax"
)

USUARIO_LAB = os.environ.get("A0Z_LAB_USER")
SENHA_LAB = os.environ.get("A0Z_LAB_PASSWORD")


def registrar_evento(tipo, usuario, grupo_teste_senha=None):
    data_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ip_origem = request.remote_addr or "desconhecido"

    usuario = usuario.replace("\n", " ").replace("\r", " ")[:50]

    registro = (
        f"{data_hora} | {tipo} | usuario={usuario} "
        f"| ip={ip_origem}"
    )

    if grupo_teste_senha:
        grupo_teste_senha = grupo_teste_senha[:50]
        registro += f" | grupo_teste_senha={grupo_teste_senha}"

    registro += "\n"

    CAMINHO_LOG.parent.mkdir(parents=True, exist_ok=True)

    with open(CAMINHO_LOG, "a", encoding="utf-8") as arquivo:
        arquivo.write(registro)


@app.route("/")
def inicio():
    return send_from_directory(WEB_DIR, "index.html")


@app.route("/style.css")
def estilo():
    return send_from_directory(WEB_DIR, "style.css")


@app.route("/script.js")
def javascript():
    return send_from_directory(WEB_DIR, "script.js")


@app.route("/sessao")
def verificar_sessao():
    return jsonify({
        "autenticado": "usuario" in session
    })


@app.route("/login", methods=["POST"])
def login():
    dados = request.get_json(silent=True) or {}

    usuario = str(dados.get("usuario", "")).strip()
    senha = str(dados.get("senha", ""))
    grupo_teste_senha = str(
        dados.get("grupo_teste_senha", "")
    ).strip()

    if len(usuario) > 50 or len(senha) > 100:
        return jsonify({"mensagem": "Dados inválidos."}), 400

    if not usuario or not senha:
        return jsonify({"mensagem": "Preencha usuário e senha."}), 400

    if not USUARIO_LAB or not SENHA_LAB:
        return jsonify({
            "mensagem": "Credenciais do laboratório não configuradas."
        }), 503

    usuario_valido = hmac.compare_digest(usuario, USUARIO_LAB)
    senha_valida = hmac.compare_digest(senha, SENHA_LAB)

    if usuario_valido and senha_valida:
        session["usuario"] = usuario
        registrar_evento("LOGIN_SUCCESS", usuario)

        return jsonify({
            "autenticado": True,
            "mensagem": "Autenticação aceita."
        })

    registrar_evento(
        "LOGIN_FAILED",
        usuario,
        grupo_teste_senha or None
    )

    return jsonify({
        "autenticado": False,
        "mensagem": "Autenticação rejeitada."
    }), 401


@app.route("/logout", methods=["POST"])
def logout():
    usuario = session.get("usuario")

    if usuario:
        registrar_evento("LOGOUT", usuario)

    session.clear()

    return jsonify({"mensagem": "Sessão encerrada."})


if __name__ == "__main__":
    app.run(debug=False)
