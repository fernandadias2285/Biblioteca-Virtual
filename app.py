from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from pathlib import Path
app = Flask(__name__, template_folder='.')
DB = Path(__file__).with_name('sugestoes.db')
with sqlite3.connect(DB) as db:
    db.execute('CREATE TABLE IF NOT EXISTS sugestoes (id INTEGER PRIMARY KEY, nome TEXT, titulo TEXT, categoria TEXT, artista TEXT, comentario TEXT)')
@app.route('/')
def inicio():
    return render_template('index.html')
@app.route('/cadastro.html', methods=['GET','POST'])
def cadastro():
    with sqlite3.connect(DB) as db:
        if request.method == 'POST':
            dados = [request.form.get(k,'').strip() for k in ('nome','titulo','categoria','artista','comentario')]
            if not all(dados[:4]) or dados[2] not in ('Música','Podcast','Tecnologia'):
                return 'Preencha os campos obrigatórios corretamente.', 400
            db.execute('INSERT INTO sugestoes (nome,titulo,categoria,artista,comentario) VALUES (?,?,?,?,?)', dados)
            return redirect(url_for('cadastro'))
        linhas = db.execute('SELECT nome,titulo,categoria,artista,comentario FROM sugestoes ORDER BY id DESC').fetchall()
    return render_template('cadastro.html', linhas=linhas)
if __name__ == '__main__':
    app.run()
