from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# cria tabela
def criar_tabela():
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        usuario TEXT UNIQUE,
        senha TEXT
    )
    """)

    conn.commit()
    conn.close()

criar_tabela()


@app.route('/')
def home():
    return "Servidor funcionando!"


# REGISTRO
@app.route('/registrar', methods=['POST'])
def registrar():

    dados = request.json
    usuario = dados['usuario']
    senha = dados['senha']

    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM usuarios WHERE usuario=?", (usuario,))
    existe = cursor.fetchone()

    if existe:
        conn.close()
        return jsonify({
            "status": "erro",
            "mensagem": "Usuário já existe"
        })

    cursor.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
        (usuario, senha)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "status": "ok",
        "mensagem": "Usuário criado"
    })


# LOGIN
@app.route('/login', methods=['POST'])
def login():

    dados = request.json
    usuario = dados['usuario']
    senha = dados['senha']

    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE usuario=? AND senha=?",
        (usuario, senha)
    )

    encontrado = cursor.fetchone()
    conn.close()

    if encontrado:
        return jsonify({
            "status": "ok",
            "mensagem": "login bem sucedido"
        })

    return jsonify({
        "status": "erro",
        "mensagem": "login inválido"
    })


# LISTAR USUÁRIOS (SÓ PARA TESTE)
@app.route('/usuarios')
def usuarios():

    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()

    cursor.execute("SELECT usuario, senha FROM usuarios")
    dados = cursor.fetchall()

    conn.close()

    return jsonify(dados)


if __name__ == '__main__':
    app.run()
