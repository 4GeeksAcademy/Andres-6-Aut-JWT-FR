from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

from api.models import db, User

api = Blueprint("api", __name__)


@api.route("/hello", methods=["GET"])
def handle_hello():
    return jsonify({
        "message": "Hello! I'm a message that came from the backend."
    }), 200


@api.route("/signup", methods=["POST"])
def signup():
    body = request.get_json(silent=True)

    if body is None:
        return jsonify({"message": "Debes enviar datos en formato JSON"}), 400

    email = body.get("email")
    password = body.get("password")

    if not email:
        return jsonify({"message": "El email es obligatorio"}), 400

    if not password:
        return jsonify({"message": "La contraseña es obligatoria"}), 400

    user_exists = User.query.filter_by(email=email).first()

    if user_exists:
        return jsonify({"message": "Este usuario ya existe"}), 400

    hashed_password = generate_password_hash(password)

    new_user = User(
        email=email,
        password=hashed_password,
        is_active=True
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify({
        "message": "Usuario creado correctamente",
        "user": new_user.serialize()
    }), 201


@api.route("/login", methods=["POST"])
def login():
    body = request.get_json(silent=True)

    if body is None:
        return jsonify({"message": "Debes enviar datos en formato JSON"}), 400

    email = body.get("email")
    password = body.get("password")

    if not email:
        return jsonify({"message": "El email es obligatorio"}), 400

    if not password:
        return jsonify({"message": "La contraseña es obligatoria"}), 400

    user = User.query.filter_by(email=email).first()

    if user is None:
        return jsonify({"message": "Email o contraseña incorrectos"}), 401

    password_is_valid = check_password_hash(user.password, password)

    if not password_is_valid:
        return jsonify({"message": "Email o contraseña incorrectos"}), 401

    access_token = create_access_token(identity=str(user.id))

    return jsonify({
        "message": "Login correcto",
        "token": access_token,
        "user": user.serialize()
    }), 200


@api.route("/private", methods=["GET"])
@jwt_required()
def private():
    current_user_id = get_jwt_identity()

    user = User.query.get(current_user_id)

    if user is None:
        return jsonify({"message": "Usuario no encontrado"}), 404

    return jsonify({
        "message": "Acceso permitido a la ruta privada",
        "user": user.serialize()
    }), 200