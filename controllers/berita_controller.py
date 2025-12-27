from flask import Blueprint, request, jsonify, current_app
import os
from werkzeug.utils import secure_filename
from models.berita_model import BeritaModel

berita_bp = Blueprint('berita', __name__)

# GET semua berita
@berita_bp.route('/berita', methods=['GET'])
def get_all_berita():
    data = BeritaModel.get_all_berita()
    return jsonify(data), 200

# GET detail berita
@berita_bp.route('/berita/<int:id_berita>', methods=['GET'])
def get_berita_by_id(id_berita):
    data = BeritaModel.get_berita_by_id(id_berita)
    if not data:
        return jsonify({"message": "Berita tidak ditemukan"}), 404
    return jsonify(data), 200

# POST tambah berita + upload gambar
@berita_bp.route('/berita', methods=['POST'])
def create_berita():
    try:
        judul = request.form.get("judul")
        deskripsi = request.form.get("deskripsi")
        url = request.form.get("url")

        # Validasi field
        required = ["judul", "deskripsi", "url"]
        for field in required:
            if not request.form.get(field):
                return jsonify({"error": f"Field {field} wajib diisi"}), 400

        # HANDLE FILE UPLOAD
        gambar = request.files.get("gambar")
        gambar_filename = None

        if gambar:
            upload_folder = os.path.join(current_app.root_path, "static", "uploads")
            os.makedirs(upload_folder, exist_ok=True)

            gambar_filename = secure_filename(gambar.filename)
            gambar_path = os.path.join(upload_folder, gambar_filename)
            gambar.save(gambar_path)

        # Insert DB
        last_id = BeritaModel.create_berita(
            judul,
            deskripsi,
            gambar_filename,
            url
        )

        return jsonify({"message": "Berita dibuat", "id": last_id}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# PUT update berita
@berita_bp.route('/berita/<int:id_berita>', methods=['PUT'])
def update_berita(id_berita):

    judul = request.form.get("judul")
    deskripsi = request.form.get("deskripsi")
    url = request.form.get("url")

    gambar = request.files.get("gambar")
    gambar_filename = None

    if gambar:
        upload_folder = os.path.join(current_app.root_path, "static", "uploads")
        os.makedirs(upload_folder, exist_ok=True)
        gambar_filename = secure_filename(gambar.filename)
        gambar_path = os.path.join(upload_folder, gambar_filename)
        gambar.save(gambar_path)

    updated = BeritaModel.update_berita(
        id_berita,
        judul,
        deskripsi,
        gambar_filename,
        url
    )

    if not updated:
        return jsonify({"message": "Berita tidak ditemukan"}), 404

    return jsonify({"message": "Berita diupdate"}), 200


# DELETE
@berita_bp.route('/berita/<int:id_berita>', methods=['DELETE'])
def delete_berita(id_berita):
    deleted = BeritaModel.delete_berita(id_berita)

    if not deleted:
        return jsonify({"message": "Berita tidak ditemukan"}), 404

    return jsonify({"message": "Berita dihapus"}), 200
