import os

from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_migrate import Migrate

from api.admin import setup_admin
from api.commands import setup_commands
from api.models import db
from api.routes import api
from api.utils import APIException, generate_sitemap

DIST_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../dist"))

app = Flask(__name__, static_folder=None)
app.url_map.strict_slashes = False

db_url = os.getenv("DATABASE_URL")
if db_url:
    app.config["SQLALCHEMY_DATABASE_URI"] = db_url.replace("postgres://", "postgresql://")
else:
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////tmp/test.db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["JWT_SECRET_KEY"] = os.getenv(
    "FLASK_APP_KEY",
    "change-this-development-jwt-secret-key-before-deploying",
)

db.init_app(app)
Migrate(app, db)
JWTManager(app)
CORS(app)

setup_admin(app)
setup_commands(app)
app.register_blueprint(api, url_prefix="/api")


@app.errorhandler(APIException)
def handle_invalid_usage(error):
    return jsonify(error.to_dict()), error.status_code


@app.route("/")
def sitemap():
    if os.getenv("FLASK_DEBUG") == "1":
        return generate_sitemap(app)

    index_path = os.path.join(DIST_DIR, "index.html")
    if os.path.exists(index_path):
        return send_from_directory(DIST_DIR, "index.html")

    return generate_sitemap(app)


@app.route("/<path:path>")
def serve_react_app(path):
    file_path = os.path.join(DIST_DIR, path)
    if os.path.exists(file_path):
        return send_from_directory(DIST_DIR, path)

    index_path = os.path.join(DIST_DIR, "index.html")
    if os.path.exists(index_path):
        return send_from_directory(DIST_DIR, "index.html")

    return jsonify({"message": "React build not found. Run npm run build first."}), 404


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 3001))
    app.run(host="0.0.0.0", port=port, debug=os.getenv("FLASK_DEBUG") == "1")
