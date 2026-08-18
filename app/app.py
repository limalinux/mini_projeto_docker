from flask import Flask
import psycopg2

app = Flask(__name__)


@app.route("/")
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

    html = "<h1>Lista de Usuários</h1><ul>"

    for usuario in usuarios:
        html += f"<li>{usuario[0]} - {usuario[1]}</li>"

    html += "</ul>"

    return html
    
@app.route("/health")
def health():
    return "OK", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

