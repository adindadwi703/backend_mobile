# controllers_admin/manajemen_tenagamedis_controller.py
from flask import Blueprint, request, jsonify
from models.konsultasi_model import KonsultasiModel

manajemen_tenaga_medis_bp = Blueprint('manajemen_tenaga_medis_bp', __name__)

# ===============================
# 1. GET Semua Tenaga Medis
# ===============================
@manajemen_tenaga_medis_bp.route('/', methods=['GET'])
def get_all_tenaga_medis():
    try:
        data = KonsultasiModel.get_all_konsultasi()
        return jsonify({
            "status": "success",
            "data": data
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


# ===============================
# 2. GET Tenaga Medis By ID
# ===============================
@manajemen_tenaga_medis_bp.route('/<int:id_konsultasi>', methods=['GET'])
def get_tenaga_medis_by_id(id_konsultasi):
    try:
        row = KonsultasiModel.get_konsultasi_by_id(id_konsultasi)
        if row:
            return jsonify({"status": "success", "data": row}), 200
        return jsonify({"status": "error", "message": "Data tidak ditemukan"}), 404
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


# ===============================
# 3. POST Tambah Tenaga Medis
# ===============================
@manajemen_tenaga_medis_bp.route('/', methods=['POST'])
def add_tenaga_medis():
    try:
        body = request.get_json()
        nama_dokter = body.get("nama_dokter")
        gambar     = body.get("gambar")
        nomor_wa   = body.get("nomor_wa")

        if not nama_dokter or not gambar or not nomor_wa:
            return jsonify({"status": "error", "message": "Semua field wajib diisi"}), 400

        new_id = KonsultasiModel.create_konsultasi(nama_dokter, gambar, nomor_wa)

        return jsonify({
            "status": "success",
            "message": "Tenaga medis berhasil ditambahkan",
            "id": new_id
        }), 201

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


# ===============================
# 4. PUT Update Tenaga Medis
# ===============================
@manajemen_tenaga_medis_bp.route('/<int:id_konsultasi>', methods=['PUT'])
def update_tenaga_medis(id_konsultasi):
    try:
        body = request.get_json()
        nama_dokter = body.get("nama_dokter")
        gambar     = body.get("gambar")
        nomor_wa   = body.get("nomor_wa")

        updated = KonsultasiModel.update_konsultasi(id_konsultasi, nama_dokter, gambar, nomor_wa)

        if updated:
            return jsonify({"status": "success", "message": "Data berhasil diperbarui"}), 200
        return jsonify({"status": "error", "message": "Update gagal"}), 400

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


# ===============================
# 5. DELETE Tenaga Medis
# ===============================
@manajemen_tenaga_medis_bp.route('/<int:id_konsultasi>', methods=['DELETE'])
def delete_tenaga_medis(id_konsultasi):
    try:
        deleted = KonsultasiModel.delete_konsultasi(id_konsultasi)

        if deleted:
            return jsonify({"status": "success", "message": "Data berhasil dihapus"}), 200
        return jsonify({"status": "error", "message": "Data tidak ditemukan"}), 404

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
