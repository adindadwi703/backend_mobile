# controllers/rujukan_controller.py
from flask import Blueprint, request, jsonify
from models.rujukan_model import RujukanModel
from werkzeug.utils import secure_filename
import os

UPLOAD_FOLDER = "static/uploads"

rujukan_bp = Blueprint("rujukan_bp", __name__)

# GET: Semua rujukan
@rujukan_bp.route("/rujukan", methods=["GET"])
def get_all():
    data = RujukanModel.get_all_rujukan()
    return jsonify({
        "success": True,
        "data": data
    })

# GET: rujukan by ID
@rujukan_bp.route("/rujukan/<int:id_rujukan>", methods=["GET"])
def get_by_id(id_rujukan):
    row = RujukanModel.get_rujukan_by_id(id_rujukan)
    if row:
        return jsonify({"success": True, "data": row})
    return jsonify({"success": False, "message": "Data tidak ditemukan"}), 404

# POST: tambah rujukan
@rujukan_bp.route("/rujukan", methods=["POST"])
def create_rujukan():
    # Ambil data form
    nama_rs = request.form.get("nama_rs")
    maps_url = request.form.get("maps_url")
    gambar = request.files.get("gambar")

    if not all([nama_rs, maps_url, gambar]):
        return jsonify({
            "success": False,
            "message": "Field tidak lengkap"
        }), 400

    # Pastikan folders ada
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)

    # Simpan file
    filename = secure_filename(gambar.filename)
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    gambar.save(filepath)

    # Simpan data ke DB
    new_id = RujukanModel.create_rujukan(nama_rs, filename, maps_url)

    return jsonify({
        "success": True,
        "message": "Rujukan berhasil ditambahkan",
        "id_rujukan": new_id
    }), 201

# PUT: update rujukan
@rujukan_bp.route("/rujukan/<int:id_rujukan>", methods=["PUT"])
def update(id_rujukan):
    data = request.json
    nama_rs = data.get("nama_rs")
    gambar = data.get("gambar")
    maps_url = data.get("maps_url")

    updated = RujukanModel.update_rujukan(id_rujukan, nama_rs, gambar, maps_url)

    if updated:
        return jsonify({"success": True, "message": "Rujukan berhasil diperbarui"})
    return jsonify({"success": False, "message": "Gagal memperbarui data"}), 400

# DELETE: hapus rujukan
@rujukan_bp.route("/rujukan/<int:id_rujukan>", methods=["DELETE"])
def delete(id_rujukan):
    deleted = RujukanModel.delete_rujukan(id_rujukan)
    if deleted:
        return jsonify({"success": True, "message": "Rujukan berhasil dihapus"})
    return jsonify({"success": False, "message": "Gagal menghapus data"}), 400
