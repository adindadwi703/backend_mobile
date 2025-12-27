from flask import Flask, send_from_directory
from flask_cors import CORS

from controllers.auth_controller import auth_bp
from controllers.screening_controller import screening_bp
from controllers.berita_controller import berita_bp
from controllers.konsultasi_controller import konsultasi_bp
from controllers.rujukan_controller import rujukan_bp

# CONTROLLER ADMIN
from controllers.controllers_admin.manajemen_controller import manajemen_bp
from controllers.controllers_admin.manajemen_tenagamedis_controller import (
    manajemen_tenaga_medis_bp
)
from controllers.controllers_admin.manajemen_faskes_controller import manajemen_faskes_bp

from models.user_model import UserModel
from models.screening_model import ScreeningModel
from models.berita_model import BeritaModel
from models.konsultasi_model import KonsultasiModel
from models.rujukan_model import RujukanModel


def create_app():
    app = Flask(__name__)
    CORS(app)

    # CREATE TABLE
    UserModel.create_table()
    ScreeningModel.create_table()
    BeritaModel.create_table()
    KonsultasiModel.create_table()
    RujukanModel.create_table()

    # REGISTER BLUEPRINT USER
    app.register_blueprint(auth_bp, url_prefix="/api")
    app.register_blueprint(screening_bp, url_prefix="/api")
    app.register_blueprint(berita_bp, url_prefix="/api")
    app.register_blueprint(konsultasi_bp, url_prefix="/api")
    app.register_blueprint(rujukan_bp, url_prefix="/api")

    # REGISTER BLUEPRINT ADMIN
    app.register_blueprint(manajemen_bp, url_prefix="/api/admin")
    app.register_blueprint(
        manajemen_tenaga_medis_bp,
        url_prefix="/api/admin/tenagamedis"
    )
    app.register_blueprint(
        manajemen_faskes_bp,
        url_prefix="/api/admin/faskes"
    )

    @app.route("/")
    def home():
        return "Backend Flask Aktif!"

    @app.route("/static/uploads/profile/<path:filename>")
    def serve_profile_images(filename):
        return send_from_directory("static/uploads/profile", filename)

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=5000, debug=True)
