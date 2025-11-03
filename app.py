from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'segredo'

@app.route("/", methods=["GET"])
def form():
    return render_template("form.html")

@app.route("/processo", methods=["POST"])
def processo():
    nome = request.form["nome"]
    cor = request.form["cor"]
    # rota que mostra a saudação
    return redirect(url_for('saudacao', nome=nome, cor=cor))

@app.route("/saudacao/<nome>/<cor>")
def saudacao(nome, cor):
    return render_template("saudacao.html", nome=nome, cor=cor)

if __name__ == "__main__":
    app.run(debug=True)
