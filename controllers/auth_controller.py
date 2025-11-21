from flask import Blueprint, request, jsonify
from models.user_model import UserModel
import hashlib

auth = Blueprint('auth', __name__)

# Endpoint Register
@auth.route("/register", methods=["POST"])
def register():
    data = request.json

    nama = data.get("nama")
    email = data.get("email")
    password = data.get("password")

    if not nama or not email or not password:
        return jsonify({"error": "Data tidak lengkap"}), 400

    # Enkripsi password sederhana (hash SHA256)
    hashed = hashlib.sha256(password.encode()).hexdigest()

    try:
        UserModel.register_user(nama, email, hashed)
        return jsonify({"status": "success", "message": "User berhasil registrasi"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    

@auth.route("/login", methods=["POST"])
def login():
    data = request.json

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email dan password wajib diisi"}), 400

    # Hash ulang password input
    hashed = hashlib.sha256(password.encode()).hexdigest()

    user = UserModel.login_user(email, hashed)

    if user:
        return jsonify({
            "status": "success",
            "message": "Login berhasil",
            "user": {
                "id": user["id"],
                "nama": user["nama"],
                "email": user["email"]
            }
        })
    else:
        return jsonify({"status": "failed", "message": "Email atau password salah"}), 401

