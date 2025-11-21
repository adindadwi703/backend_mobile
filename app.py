from flask import Flask, jsonify, request
from flask_cors import CORS   # ← import di atas
from controllers.auth_controller import auth
from controllers.screening_controller import screening_bp
from models.user_model import UserModel
from models.screening_model import ScreeningModel
from controllers.hasilscreening_controller import hasilscreening_bp
from models.hasilscreening_model import HasilScreeningModel


app = Flask(__name__)
CORS(app)   

# Buat tabel jika belum ada
UserModel.create_table()
ScreeningModel.create_table()
HasilScreeningModel.create_table()

# Register blueprint (controller)
app.register_blueprint(auth, url_prefix="/api")
app.register_blueprint(screening_bp, url_prefix="/api")
app.register_blueprint(hasilscreening_bp, url_prefix="/api")

# Controller sederhana
# @app.route("/")
# def home():
#     return "Backend Flask Aktif!"

# @app.route("/api/data", methods=["GET"])
# def get_data():
#     return jsonify({"message": "Data dari backend"})

# @app.route("/api/send", methods=["POST"])
# def send_data():
#     content = request.json
#     return jsonify({
#         "status": "success",
#         "received": content
#     })

if __name__ == "__main__":
    app.run(debug=True)
