# controllers/konsultasi_controller.py
from flask import Blueprint, request, jsonify, send_from_directory
from models.konsultasi_model import KonsultasiModel
import os

konsultasi_bp = Blueprint("konsultasi_bp", __name__)

UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# ======================================================
# ROUTE STATIC UPLOADS
# Agar Flutter bisa akses gambar dokter
# ======================================================
@konsultasi_bp.route('/static/uploads/<path:filename>')
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

# ======================================================
# GET semua dokter
# ======================================================
@konsultasi_bp.route("/konsultasi", methods=["GET"])
def get_all_konsultasi():
    try:
        data = KonsultasiModel.get_all_konsultasi()
        return jsonify(data), 200
    except Exception as e:
        print("Error:", e)
        return jsonify({"error": "Gagal mengambil data konsultasi"}), 500

# ======================================================
# GET by id
# ======================================================
@konsultasi_bp.route("/konsultasi/<int:id_konsultasi>", methods=["GET"])
def get_konsultasi_by_id(id_konsultasi):
    try:
        data = KonsultasiModel.get_konsultasi_by_id(id_konsultasi)
        if data:
            return jsonify(data), 200
        return jsonify({"error": "Data tidak ditemukan"}), 404
    except Exception as e:
        print("Error:", e)
        return jsonify({"error": "Gagal mengambil data"}), 500

# ======================================================
# POST create
# ======================================================
@konsultasi_bp.route("/konsultasi", methods=["POST"])
def create_konsultasi():
    try:
        nama_dokter = request.form.get("nama_dokter")
        nomor_wa = request.form.get("nomor_wa")
        gambar_file = request.files.get("gambar")

        if not nama_dokter or not nomor_wa or not gambar_file:
            return jsonify({"error": "Semua field harus diisi"}), 400

        # Validasi ekstensi file
        if '.' not in gambar_file.filename or gambar_file.filename.rsplit('.', 1)[1].lower() not in ALLOWED_EXTENSIONS:
            return jsonify({"error": "Format file tidak didukung"}), 400

        # Simpan file
        gambar_path = os.path.join(UPLOAD_FOLDER, gambar_file.filename)
        gambar_file.save(gambar_path)

        last_id = KonsultasiModel.create_konsultasi(
            nama_dokter,
            gambar_file.filename,
            nomor_wa
        )

        return jsonify({
            "message": "Data konsultasi berhasil ditambahkan",
            "id": last_id
        }), 201

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

# ======================================================
# PUT update
# ======================================================
@konsultasi_bp.route("/konsultasi/<int:id_konsultasi>", methods=["PUT"])
def update_konsultasi(id_konsultasi):
    try:
        # Terima data JSON
        body = request.json
        nama_dokter = body.get("nama_dokter")
        gambar = body.get("gambar")
        nomor_wa = body.get("nomor_wa")

        # Pastikan setidaknya satu field ada
        if not nama_dokter and not gambar and not nomor_wa:
            return jsonify({"error": "Tidak ada field untuk diperbarui"}), 400

        updated = KonsultasiModel.update_konsultasi(id_konsultasi, nama_dokter, gambar, nomor_wa)

        if updated:
            return jsonify({"message": "Data berhasil diperbarui"}), 200
        return jsonify({"error": "Data tidak ditemukan"}), 404

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": "Gagal memperbarui data"}), 500

# ======================================================
# DELETE
# ======================================================
@konsultasi_bp.route("/konsultasi/<int:id_konsultasi>", methods=["DELETE"])
def delete_konsultasi(id_konsultasi):
    try:
        deleted = KonsultasiModel.delete_konsultasi(id_konsultasi)
        if deleted:
            return jsonify({"message": "Data berhasil dihapus"}), 200
        return jsonify({"error": "Data tidak ditemukan"}), 404

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": "Gagal menghapus data"}), 500
