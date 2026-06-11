from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_jwt_extended import (
    JWTManager,
    create_access_token,
    jwt_required,
    get_jwt_identity
)
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# CONFIGURACIÓN
app.config["JWT_SECRET_KEY"] = "super-secret-key"

# EXTENSIONES
CORS(app)
jwt = JWTManager(app)

# BASE DE DATOS TEMPORAL
users = []

# RUTA TEST
@app.route("/api/hello", methods=["GET"])
def hello():
    return jsonify({"message": "Hello! I'm a message that came from the backend."}), 200


# SIGNUP
@app.route("/api/signup", methods=["POST"])
def signup():
    body = request.get_json()

    email = body.get("email")
    password = body.get("password")

    if not email or not password:
        return jsonify({"message": "Faltan datos"}), 400

    for user in users:
        if user["email"] == email:
            return jsonify({"message": "Usuario ya existe"}), 400

    new_user = {
        "id": len(users) + 1,
        "email": email,
        "password": generate_password_hash(password)
    }

    users.append(new_user)

    return jsonify({"message": "Usuario creado correctamente"}), 201


# LOGIN
@app.route("/api/login", methods=["POST"])
def login():
    body = request.get_json()

    email = body.get("email")
    password = body.get("password")

    if not email or not password:
        return jsonify({"message": "Faltan datos"}), 400

    for user in users:
        if user["email"] == email and check_password_hash(user["password"], password):
            token = create_access_token(identity=str(user["id"]))
            return jsonify({"token": token}), 200

    return jsonify({"message": "Credenciales incorrectas"}), 401


# PRIVATE
@app.route("/api/private", methods=["GET"])
@jwt_required()
def private():
    user_id = int(get_jwt_identity())

    for user in users:
        if user["id"] == user_id:
            return jsonify({
                "message": "Acceso permitido",
                "user": {
                    "id": user["id"],
                    "email": user["email"]
                }
            }), 200

    return jsonify({"message": "Usuario no encontrado"}), 404


# RUN
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3001, debug=True)