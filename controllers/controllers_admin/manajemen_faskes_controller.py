from flask import Blueprint, jsonify, request
from models.rujukan_model import RujukanModel

manajemen_faskes_bp = Blueprint("manajemen_faskes_bp", __name__)

# ===============================
# GET semua faskes
# ===============================
@manajemen_faskes_bp.route("/", methods=["GET"])
def get_all_faskes():
    try:
        data = RujukanModel.get_all_rujukan()

        # 🔥 ALIAS id_rujukan → id_faskes (UNTUK FRONTEND)
        for item in data:
            item["id_faskes"] = item["id_rujukan"]

        return jsonify({
            "status": "success",
            "data": data
        }), 200

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


# ===============================
# GET faskes by id
# ===============================
@manajemen_faskes_bp.route("/<int:id_rujukan>", methods=["GET"])
def get_faskes_by_id(id_rujukan):
    try:
        row = RujukanModel.get_rujukan_by_id(id_rujukan)

        if row:
            row["id_faskes"] = row["id_rujukan"]
            return jsonify({
                "status": "success",
                "data": row
            }), 200

        return jsonify({
            "status": "error",
            "message": "Data tidak ditemukan"
        }), 404

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


# ===============================
# POST tambah faskes
# ===============================
@manajemen_faskes_bp.route("/", methods=["POST"])
def add_faskes():
    try:
        body = request.get_json()

        nama_rs = body.get("nama_rs")
        gambar = body.get("gambar")
        maps_url = body.get("maps_url")

        if not nama_rs or not gambar or not maps_url:
            return jsonify({
                "status": "error",
                "message": "Semua field wajib diisi"
            }), 400

        new_id = RujukanModel.create_rujukan(
            nama_rs, gambar, maps_url
        )

        return jsonify({
            "status": "success",
            "id_rujukan": new_id,
            "id_faskes": new_id
        }), 201

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


# ===============================
# PUT update faskes
# ===============================
@manajemen_faskes_bp.route("/<int:id_rujukan>", methods=["PUT"])
def update_faskes(id_rujukan):
    try:
        body = request.get_json()

        nama_rs = body.get("nama_rs")
        gambar = body.get("gambar")
        maps_url = body.get("maps_url")

        updated = RujukanModel.update_rujukan(
            id_rujukan, nama_rs, gambar, maps_url
        )

        if updated:
            return jsonify({"status": "success"}), 200

        return jsonify({
            "status": "error",
            "message": "Update gagal"
        }), 400

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


# ===============================
# DELETE faskes
# ===============================
@manajemen_faskes_bp.route("/<int:id_rujukan>", methods=["DELETE"])
def delete_faskes(id_rujukan):
    try:
        deleted = RujukanModel.delete_rujukan(id_rujukan)

        if deleted:
            return jsonify({"status": "success"}), 200

        return jsonify({
            "status": "error",
            "message": "Data tidak ditemukan"
        }), 404

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500
