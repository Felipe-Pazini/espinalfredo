from flask import Flask, render_template

app = Flask(__name__)

# Rota para a página inicial (inicio.html)
@app.route('/')
@app.route('/inicio')
def inicio():
    return render_template('inicio.html')

# Rota para a página de cadastro
@app.route('/cadastro')
def cadastro():
    return render_template('cadastro.html')

# Rota para a página de contato
@app.route('/contato')
def contato():
    return render_template('contato.html')

# Rota para a página 'sobre'
@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

# Rota para a página da tabela
@app.route('/tabela')
def tabela():
    return render_template('tabela.html')

if __name__ == '__main__':
    app.run(debug=True)
