# controllers/screening_controller.py
from flask import Blueprint, request, jsonify
from models.screening_model import ScreeningModel

screening_bp = Blueprint("screening_bp", __name__)

# --- List pertanyaan sesuai permintaan ---
PERTANYAAN_LIST = [
    "Batuk berdahak lebih dari 2 minggu.",
    "Demam lama pada sore/malam.",
    "Berkeringat di malam hari.",
    "Penurunan berat badan tanpa sebab.",
    "Nafsu makan menurun.",
    "Sering lelah."
]

# --- Fungsi hitung risiko berdasarkan list angka ---
def hitung_risiko(jawaban):
    # jawaban = [1,0,1,1,0,1]
    skor = sum(jawaban)

    if skor >= 3:
        return "tinggi", "Anda memiliki gejala yang berpotensi serius."
    else:
        return "rendah", "Gejala Anda tidak menunjukkan risiko serius."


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

        # Hitung risiko lewat angka
        risk, detail = hitung_risiko(body["jawaban"])

        last_id = ScreeningModel.create_screening(
            nama=body["nama"],
            usia=int(body["usia"]) if body["usia"] != "" else None,
            jenis_kelamin=body["jenisKelamin"],
            riwayat=body.get("riwayat", ""),
            jawaban=body["jawaban"]
        )

        return jsonify({
            "status": "success",
            "message": "Screening berhasil disimpan!",
            "id": last_id,
            "risk": risk,
            "detail": detail
        })

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500



@screening_bp.route("/screening/<int:screening_id>", methods=["GET"])
def get_screening_by_id(screening_id):
    try:
        data = ScreeningModel.get_screening_by_id(screening_id)
        if not data:
            return jsonify({"status": "error", "message": "Data tidak ditemukan"}), 404

        # Hitung risiko berdasarkan jawaban array
        risk, detail = hitung_risiko(data["jawaban"])

        return jsonify({
            "status": "success",
            "data": data,
            "risk": risk,
            "detail": detail
        })

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500



@screening_bp.route("/hasil-screening", methods=["GET"])
def get_hasil_screening():
    try:
        data = ScreeningModel.get_all_screening()
        if not data:
            return jsonify({"status": "error", "message": "Belum ada data screening"}), 404

        latest = data[0]  # data terbaru

        # Risiko berdasarkan jawaban angka
        risk, desc = hitung_risiko(latest["jawaban"])

        # Format jawaban lengkap utk frontend
        formatted_jawaban = []
        for i, val in enumerate(latest["jawaban"]):
            formatted_jawaban.append({
                "pertanyaan": PERTANYAAN_LIST[i],
                "jawab": "Ya" if val == 1 else "Tidak"
            })

        return jsonify({
            "status": "success",
            "risk": risk,
            "description": desc,
            "jawaban": formatted_jawaban
        })

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
