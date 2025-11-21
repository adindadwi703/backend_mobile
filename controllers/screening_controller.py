# controllers/screening_controller.py
from flask import Blueprint, request, jsonify
from models.screening_model import ScreeningModel

screening_bp = Blueprint("screening_bp", __name__)

@screening_bp.route("/screening", methods=["GET"])
def get_screenings():
    try:
        data = ScreeningModel.get_all_screening()
        return jsonify({"status": "success", "data": data})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@screening_bp.route("/screening", methods=["POST"])
def create_screening():
    try:
        body = request.get_json()
        required = ["nama", "usia", "jenisKelamin", "riwayat", "jawaban"]
        for r in required:
            if r not in body:
                return jsonify({"status": "error", "message": f"Field '{r}' wajib"}), 400

        # sesuaikan nama parameter model (jenis_kelamin)
        last_id = ScreeningModel.create_screening(
            nama=body["nama"],
            usia=int(body["usia"]) if body["usia"] != "" else None,
            jenis_kelamin=body["jenisKelamin"],
            riwayat=body.get("riwayat", ""),
            jawaban=body["jawaban"]
        )

        return jsonify({"status": "success", "message": "Screening berhasil disimpan!", "id": last_id})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
