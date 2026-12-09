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

#FAZER O app RODAR
if __name__ == '__main__':
    app.run(debug=True)
