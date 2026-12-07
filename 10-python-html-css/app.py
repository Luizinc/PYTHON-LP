from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

#o enderço do site mudou
@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

@app.route('/servicos')
def servicos():
    return render_template('servicos.html')

#função para executar o arquivo python(app.py)
if __name__ == '__main__':
    app.run(debug=True)

