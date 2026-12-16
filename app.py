from flask import Flask, render_template

app = Flask(__name__)

# ALUNO A
@app.route("/")
def index():
    return render_template("index.html", anoAtual=2026)

@app.route("/sobre")
def sobre():
    return render_template("sobre.html", anoAtual=2026)

@app.route("/servicos")
def servicos():
    return render_template("servicos.html", anoAtual=2026)

# ALUNO B
@app.route("/solucoes")
def solucoes():
    return render_template("solucoes.html", anoAtual=2026)

@app.route("/tecnologias")
def tecnologias():
    return render_template("tecnologias.html", anoAtual=2026)

@app.route("/contato")
def contato():
    return render_template("contato.html", anoAtual=2026)

if __name__ == "__main__":
    app.run(debug=True)