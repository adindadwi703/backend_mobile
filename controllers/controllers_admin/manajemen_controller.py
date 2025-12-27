from flask import Blueprint, jsonify
from models.user_model import UserModel

manajemen_bp = Blueprint("manajemen_bp", __name__)

@manajemen_bp.route("/users", methods=["GET"])
def get_users():
    try:
        model = UserModel()
        users = model.get_all_users()

        return jsonify({
            "status": "success",
            "data": users
        }), 200

    except Exception as e:
        print("Error:", e)
        return jsonify({
            "status": "error",
            "message": "Gagal mengambil data user"
        }), 500
