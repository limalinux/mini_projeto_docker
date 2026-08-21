from flask import Flask, jsonify, request
import psycopg2


app = Flask(__name__)


# GET - Listar usuarios
@app.route("/usuarios")
def home():
    conn = psycopg2.connect(
        host="db",
        database="appdb",
        user="devops",
        password="senha123"
    )

    cur = conn.cursor()
    cur.execute("SELECT id, nome FROM usuarios;")
    usuarios = cur.fetchall()

    cur.close()
    conn.close()

    dados = []

    for usuario in usuarios:
        dados.append({
            "id": usuario[0],
            "nome": usuario[1]
        })

    return jsonify(dados)


# POST - Criar usuario
@app.route("/usuarios", methods=["POST"])
def criar_usuario():
    dados = request.get_json()

    if not dados or "nome" not in dados:
        return jsonify({
            "erro": "Campo nome e obrigatorio"
        }), 400

    nome = dados["nome"]

    conn = psycopg2.connect(
        host="db",
        database="appdb",
        user="devops",
        password="senha123"
    )

    cur = conn.cursor()

    cur.execute(
        "INSERT INTO usuarios (nome) VALUES (%s);",
        (nome,)
    )

    conn.commit()

    cur.close()
    conn.close()

    return jsonify({
        "mensagem": "criado",
        "nome": nome
    }), 201

# DELETE - Remover usuario
@app.route("/usuarios/<int:id>", methods=["DELETE"])
def deletar_usuario(id):
    conn = psycopg2.connect(
        host="db",
        database="appdb",
        user="devops",
        password="senha123"
    )

    cur = conn.cursor()

    cur.execute(
        "DELETE FROM usuarios WHERE id = %s;",
        (id,)
    )

    if cur.rowcount == 0:
        conn.rollback()

        cur.close()
        conn.close()

        return jsonify({
            "erro": "Usuario nao encontrado"
        }), 404

    conn.commit()

    cur.close()
    conn.close()

    return jsonify({
        "mensagem": "Usuario removido",
        "id": id
    }), 200


# PUT - Atualizar usuario
@app.route("/usuarios/<int:id>", methods=["PUT"])
def atualizar_usuario(id):
    dados = request.get_json()

    conn = psycopg2.connect(
        host="db",
        database="appdb",
        user="devops",
        password="senha123"
    )

    cur = conn.cursor()

    cur.execute(
        "UPDATE usuarios SET nome = %s WHERE id = %s;",
        (dados["nome"], id)
    )

    if cur.rowcount == 0:
        conn.rollback()

        cur.close()
        conn.close()

        return jsonify({
            "erro": "Usuario nao encontrado"
        }), 404

    conn.commit()

    cur.close()
    conn.close()

    return jsonify({
        "mensagem": "Usuario atualizado",
        "id": id,
        "nome": dados["nome"]
    }), 200
    
    
    
# HEALTH
@app.route("/health")
def health():
    return "OK", 200


# TESTE
@app.route("/teste")
def teste():
    return jsonify({
        "nome": "David",
        "curso": "DevOps",
        "status": "OK"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)