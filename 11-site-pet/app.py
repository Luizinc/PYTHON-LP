from datetime import datetime
from flask import Flask, render_template

#CARREGAR AS FUCIONALIDADES DO FLASK NA VARIAVEL app
app = Flask(__name__)

#ATUALIZAR A DATA NO RODAPE DAS PAGINAS
@app.context_processor
def atualizar_data():
    return{ 'anoAtual': datetime.now().year }

#CARREGAR A PAGINA index.html.
@app.route('/')
def index():
    return render_template('index.html')

#CARREGAR A PAGINA sobre.html.
@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

#CARREGAR A PAGINA servicos.html.
@app.route('/servicos')
def servicos():
    return render_template('servicos.html')

#CARREGAR A PAGINA produtos.html.
@app.route('/produtos')
def produtos():
    return render_template('produtos.html')

#FAZER O app RODAR
if __name__ == '__main__':
    app.run(debug=True)
