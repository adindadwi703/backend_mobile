from flask import Blueprint, request, jsonify
from flask_cors import CORS
from models.user_model import UserModel
from werkzeug.utils import secure_filename
import os
import jwt
import datetime

auth_bp = Blueprint("auth_bp", __name__)
CORS(auth_bp)

# ===============================
# CONFIG
# ===============================
SECRET_KEY = "kunci-super-rahasia-123"
UPLOAD_FOLDER = "static/uploads/profile"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif"}

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


# =======================================================
# 📌 REGISTER
# =======================================================
@auth_bp.route("/register", methods=["POST"])
def register():
    try:
        data = request.get_json()

        nama = data.get("nama")
        email = data.get("email")
        password = data.get("password")

        if not nama or not email or not password:
            return jsonify({"status": "error", "message": "Semua kolom wajib diisi!"}), 400

        existing_user = UserModel.get_user_by_email(email)
        if existing_user:
            return jsonify({"status": "error", "message": "Email sudah terdaftar!"}), 409

        new_id = UserModel.register_user(nama, email, password)

        return jsonify({
            "status": "success",
            "message": "Registrasi berhasil!",
            "user_id": new_id
        }), 201

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


# =======================================================
# 📌 LOGIN + JWT
# =======================================================
@auth_bp.route("/login", methods=["POST"])
def login():
    try:
        data = request.get_json()

        email = data.get("email")
        password = data.get("password")

        if not email or not password:
            return jsonify({"status": "error", "message": "Email & password wajib diisi!"}), 400

        user = UserModel.get_user_by_email(email)

        if not user:
            return jsonify({"status": "error", "message": "Email tidak ditemukan!"}), 401

        if not UserModel.verify_password(password, user["password"]):
            return jsonify({"status": "error", "message": "Password salah!"}), 401

        # =========================
        # 🔥 BUAT JWT TOKEN
        # =========================
        token = jwt.encode({
            "id": user["id"],
            "email": user["email"],
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=12)
        }, SECRET_KEY, algorithm="HS256")

        return jsonify({
            "status": "success",
            "message": "Login berhasil!",
            "token": token,
            "user": {
                "id": user["id"],
                "nama": user["nama"],
                "email": user["email"]
            }
        }), 200

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


# =======================================================
# 📌 UPDATE PROFILE + FOTO
# =======================================================
@auth_bp.route("/profile/<int:user_id>", methods=["PUT"])
def update_profile(user_id):
    try:
        nama = request.form.get("nama")
        email = request.form.get("email")

        user = UserModel.get_user_by_id(user_id)
        if not user:
            return jsonify({"status": "error", "message": "User tidak ditemukan"}), 404

        filename = user.get("foto")  # default foto lama

        if "foto" in request.files:
            file = request.files["foto"]

            if file.filename != "" and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                file.save(os.path.join(UPLOAD_FOLDER, filename))

        # UPDATE DATABASE
        UserModel.update_user_safe(user_id, nama, email, filename)

        return jsonify({
            "status": "success",
            "message": "Profil berhasil diperbarui",
            "data": {
                "id": user_id,
                "nama": nama if nama else user["nama"],
                "email": email if email else user["email"],
                "foto": filename
            }
        }), 200

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
    
# =======================================================
# 🗑️ DELETE FOTO PROFIL
# =======================================================
@auth_bp.route("/profile/<int:user_id>/photo", methods=["DELETE"])
def delete_profile_photo(user_id):
    try:
        user = UserModel.get_user_by_id(user_id)

        if not user:
            return jsonify({"status": "error", "message": "User tidak ditemukan"}), 404

        foto = user.get("foto")

        # Hapus file foto jika ada
        if foto:
            file_path = os.path.join(UPLOAD_FOLDER, foto)
            if os.path.exists(file_path):
                os.remove(file_path)

        # Update database -> foto = NULL
        UserModel.update_user_photo(user_id, None)

        return jsonify({
            "status": "success",
            "message": "Foto profil berhasil dihapus"
        }), 200

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
