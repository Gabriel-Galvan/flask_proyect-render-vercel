from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)

CORS(app)

def conectar():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/api/login", methods=["POST"])
def login():

    data = request.get_json()

    usuario = data["username"]
    password = data["password"]

    conn = conectar()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM usuarios WHERE username=? AND password=?",
        (usuario, password)
    )

    user = cur.fetchone()

    conn.close()

    if user:

        return jsonify({
            "success": True
        })

    return jsonify({
        "success": False,
        "error": "Usuario o contraseña incorrectos"
    })


@app.route("/api/buscar_producto", methods=["POST"])
def buscar_producto():

    data = request.get_json()

    codigo = data["codigo"]

    conn = conectar()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM productos WHERE codigo=?",
        (codigo,)
    )

    producto = cur.fetchone()

    conn.close()

    if producto:

        return jsonify({
            "codigo": producto["codigo"],
            "nombre": producto["nombre"],
            "descripcion": producto["descripcion"],
            "precio": producto["precio"],
            "stock": producto["stock"],
            "categoria": producto["categoria"]
        })

    return jsonify({
        "error": "Producto no encontrado"
    })


if __name__ == "__main__":
    app.run(debug=True)