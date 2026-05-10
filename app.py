from flask import Flask, render_template, request, redirect, session, url_for
import datetime, os, smtplib
from email.mime.text import MIMEText

app = Flask(__name__)
app.secret_key = "luana_maxuel_amor_secreto"

USUARIOS = ["maxuel higino", "luana silverio", "luana silvério"]
DATA_ENCONTRO = datetime.datetime(2026, 3, 11)

SEU_EMAIL = "gmaxuel512@gmail.com"
SUA_SENHA = "wxbl jrdz kgne algr"

CARTA_TEXTO = """Luana,

Existem momentos na vida que a gente não planeja, mas que mudam tudo.
Foi assim quando te encontrei.

Desde aquele dia, cada manhã ficou mais bonita,
cada sorriso ficou mais leve, e o mundo — que antes parecia
tão comum — ganhou uma cor que eu nunca tinha visto antes.

Você tem esse jeito único de existir que me desarmou completamente.
Não foi uma coisa só. Foi tudo. O seu olhar, a sua voz,
a forma como você ri, como você pensa, como você sente.

Eu não vim aqui pra ser perfeito.
Vim aqui pra ser real, e dizer que você importa pra mim
de um jeito que as palavras quase não alcançam.

Mas eu tento. E vou continuar tentando.

Com todo o meu coração,
Maxuel 🌹"""

PERGUNTAS = [
    {
        "id": 1,
        "tipo": "fechada",
        "texto": "Numa escala de emoções, o que sinto por você é:",
        "alternativas": [
            ("A", "Uma admiração profunda e crescente 🌱"),
            ("B", "Um carinho que cresce todo dia 💛"),
            ("C", "Um amor que não consigo esconder ❤️"),
            ("D", "Todas as anteriores, ao mesmo tempo 💥"),
        ]
    },
    {
        "id": 2,
        "tipo": "fechada",
        "texto": "Quando imagino meu futuro, você aparece:",
        "alternativas": [
            ("A", "Raramente 🌫️"),
            ("B", "Às vezes 🌤️"),
            ("C", "Com frequência 🌟"),
            ("D", "Em todos os cenários que imagino 🌠"),
        ]
    },
    {
        "id": 3,
        "tipo": "aberta",
        "texto": "O que você acha que mais admiro em você? Escreva com suas palavras:"
    },
    {
        "id": 4,
        "tipo": "fechada",
        "texto": "Se eu pudesse te oferecer algo, seria:",
        "alternativas": [
            ("A", "Segurança e proteção 🛡️"),
            ("B", "Aventuras e memórias inesquecíveis 🗺️"),
            ("C", "Lealdade e presença verdadeira 🤝"),
            ("D", "Tudo isso, incondicionalmente 💎"),
        ]
    },
    {
        "id": 5,
        "tipo": "fechada",
        "texto": "Ter um futuro com você me parece:",
        "alternativas": [
            ("A", "Um sonho distante 🌙"),
            ("B", "Uma possibilidade bonita 🌸"),
            ("C", "Algo que quero muito 🔥"),
            ("D", "A coisa mais certa que já senti 💯"),
        ]
    },
    {
        "id": 6,
        "tipo": "aberta",
        "texto": "Me conta uma coisa: o que te faz feliz de verdade?"
    },
    {
        "id": 7,
        "tipo": "especial",
        "texto": "Você estaria disposta a me permitir entrar na sua vida? Não com pressa, não com pressão. Só com cuidado, respeito e muito carinho. 💌"
    }
]

def enviar_email(respostas: dict):
    try:
        corpo = "💌 Luana respondeu o questionário!\n\n"
        for k, v in respostas.items():
            corpo += f"{k}: {v}\n\n"
        msg = MIMEText(corpo, "plain", "utf-8")
        msg["Subject"] = "💖 Luana respondeu! — Espaço do Amor"
        msg["From"] = SEU_EMAIL
        msg["To"] = SEU_EMAIL
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as s:
            s.login(SEU_EMAIL, SUA_SENHA)
            s.send_message(msg)
    except Exception as e:
        print(f"Erro ao enviar e-mail: {e}")

@app.route("/", methods=["GET", "POST"])
def login():
    erro = None
    if request.method == "POST":
        nome = request.form.get("nome", "").strip().lower()
        if nome in USUARIOS:
            session["usuario"] = nome.title()
            return redirect(url_for("menu"))
        else:
            erro = "🚫 Acesso negado. Este espaço é reservado."
    return render_template("login.html", erro=erro)

@app.route("/menu")
def menu():
    if "usuario" not in session:
        return redirect(url_for("login"))
    return render_template("menu.html", usuario=session["usuario"])

@app.route("/carta")
def carta():
    if "usuario" not in session:
        return redirect(url_for("login"))
    return render_template("carta.html", carta=CARTA_TEXTO)

@app.route("/contador")
def contador():
    if "usuario" not in session:
        return redirect(url_for("login"))
    return render_template("contador.html",
        data=DATA_ENCONTRO.strftime("%Y-%m-%dT%H:%M:%S"))

@app.route("/jogo", methods=["GET", "POST"])
def jogo():
    if "usuario" not in session:
        return redirect(url_for("login"))
    if request.method == "POST":
        respostas = {f"Pergunta {i+1}": request.form.get(f"q{i+1}", "")
                     for i in range(len(PERGUNTAS))}
        enviar_email(respostas)
        return render_template("jogo.html",
            perguntas=PERGUNTAS, finalizado=True)
    return render_template("jogo.html",
        perguntas=PERGUNTAS, finalizado=False)

@app.route("/musica")
def musica():
    if "usuario" not in session:
        return redirect(url_for("login"))
    return render_template("musica.html")

@app.route("/sair")
def sair():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True, port=5001)
