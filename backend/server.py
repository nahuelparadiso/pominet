from flask import Flask, send_from_directory, jsonify
import sqlite3
import os

app = Flask(__name__)

# ---------------------------
# Conexión a la base de datos
# ---------------------------
def get_db_connection():
    db_path = os.path.join(os.path.dirname(__file__), "../db/pominet.db")
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

# ---------------------------
# Ruta principal
# ---------------------------
@app.route("/")
def home():
    return "Servidor Pominet funcionando 🚀"

# ---------------------------
# Endpoint: Ranking de Vtubers
# ---------------------------
@app.route("/vtubers", methods=["GET"])
def list_vtubers():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, rating, description FROM vtubers ORDER BY rating DESC")
    vtubers = cursor.fetchall()
    conn.close()
    return jsonify([dict(v) for v in vtubers])

# ---------------------------
# Servir frontend
# ---------------------------
@app.route("/web")
def web():
    frontend_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../frontend"))
    return send_from_directory(frontend_path, "index.html")

@app.route("/frontend/<path:filename>")
def frontend_files(filename):
    frontend_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../frontend"))
    return send_from_directory(frontend_path, filename)

# ---------------------------
# Ejecutar servidor
# ---------------------------
if __name__ == "__main__":
    app.run(debug=True, port=5000)
