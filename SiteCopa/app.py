"""
Copa do Mundo 2026 - App Flask com dados em memória

python -m venv .venv

source .venv/bin/activate         [Linux]
source .venv/Scripts/activate     [Windows]

pip install -r requirements.txt
or
pip install flask 

"""

from flask import Flask, render_template, request, redirect, url_for
from seunome import config

app = Flask(__name__)

dados = [[config['username']]]

# Bandeiras das seleções - Wikipedia Commons (domínio público)
lista = [
    ["Brasil", "América do Sul", "5", "https://upload.wikimedia.org/wikipedia/pt/d/d0/CBF2019W.png"],
    ["Argentina", "América do Sul", "3", "https://upload.wikimedia.org/wikipedia/pt/f/fc/230px-Afa_logo.svg.png"],
    ["Alemanha", "Europa", "4", "https://upload.wikimedia.org/wikipedia/pt/a/a9/DFBEagle.png"],
    ["Itália", "Europa", "4", "https://upload.wikimedia.org/wikipedia/commons/thumb/b/bf/Logo_Italy_National_Football_Team_-_2023.svg/500px-Logo_Italy_National_Football_Team_-_2023.svg.png"],
    ["França", "Europa", "2", "https://upload.wikimedia.org/wikipedia/pt/2/25/Logo_Sele%C3%A7%C3%A3o_Francesa_2018.png"],
    ["Uruguai", "América do Sul", "2", "https://upload.wikimedia.org/wikipedia/pt/a/a9/Uruguay_football_association.svg.png"],
    ["Espanha", "Europa", "1", "https://upload.wikimedia.org/wikipedia/pt/3/31/Spain_National_Football_Team_badge.png"],
    ["Inglaterra", "Europa", "1", "https://images.vexels.com/media/users/3/152424/isolated/preview/bdb681b6c068366fc029601cb5e7f7d2-logo-do-time-de-futebol-da-inglaterra.png"],
    ["Portugal", "Europa", "0", "https://upload.wikimedia.org/wikipedia/pt/thumb/7/75/Portugal_FPF.png/250px-Portugal_FPF.png"],
]


@app.get("/")
def home():
    return render_template("base.html", lista_front=lista, lista_dados=dados)


@app.post("/sort")
def sort():
    if lista != []:
        print(f'** Ordenando a lista **')
        lista.sort()
    return redirect(url_for("home"))


@app.post("/reverse")
def reverse():
    global lista
    if lista != []:
        print(f'** Invertendo a lista **')
        lista = sorted(lista, reverse=True, key=lambda x: x[0])
    return redirect(url_for("home"))


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8080, debug=True)