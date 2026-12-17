from flask import Flask, render_template, request

from dados import faixas
from radio import minutos_restantes, registrar

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def painel():
    aviso = None
    minutos = minutos_restantes(faixas)

    if request.method == "POST":
        # Substitua a resposta provisória. Revise também o restante da rota.
        codigo = request.form.get('codigo', '')
        registro = registrar(faixas, codigo)

        if registro == 'ok':
            aviso = 'registrada'
        elif registro == 'repetida':
            aviso = 'ja tocou'
        elif registro == 'inexistente':
            aviso = 'codigo inexistente'
        elif registro == 'vazio':
            aviso = 'informe o codigo'

    return render_template("painel.html", faixas=faixas, minutos=minutos_restantes(faixas), aviso=aviso)


if __name__ == "__main__":
    app.run()
