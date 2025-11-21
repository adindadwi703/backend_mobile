from flask import Blueprint, request, jsonify
from models.hasilscreening_model import HasilScreeningModel
import json

hasilscreening_bp = Blueprint("hasilscreening", __name__)

# ====== RUMUS OTOMATIS ======
def hitung_risiko(score):
    if score <= 3:
        return "Resiko Rendah", "Anda melaporkan gejala ringan.", [
            "Tetap jaga pola hidup sehat",
            "Periksa jika gejala semakin berat",
            "Ikuti edukasi kesehatan"
        ]
    elif score <= 6:
        return "Resiko Sedang", "Gejala Anda menunjukkan kemungkinan perlu pemeriksaan.", [
            "Pantau gejala 7 hari ke depan",
            "Hindari aktivitas berat",
            "Periksa ke Puskesmas jika gejala berlanjut"
        ]
    else:
        return "Resiko Tinggi", "Anda memiliki gejala mengarah ke TB.", [
            "Segera lakukan pemeriksaan dahak atau rontgen",
            "Jangan menunda konsultasi",
            "Gunakan masker untuk menghindari penularan"
        ]

# ====== POST /api/screening ======
@hasilscreening_bp.route("/screening", methods=["POST"])
def create_screening():
    req = request.json
    answers = req["answers"]  # ini array 1/0
    user_id = req["user_id"]

    score = sum(answers)
    risk_level, desc, rekom = hitung_risiko(score)

    data = {
        "user_id": user_id,
        "answers": json.dumps(answers),
        "score": score,
        "risk_level": risk_level,
        "description": desc,
        "rekomendasi": json.dumps(rekom)
    }

    HasilScreeningModel.create(data)

    return jsonify({
        "score": score,
        "risk_level": risk_level,
        "description": desc,
        "rekomendasi": rekom
    })


# ====== GET /api/screening/latest?user=1 ======
@hasilscreening_bp.route("/screening/latest", methods=["GET"])
def get_latest():
    user_id = request.args.get("user")
    data = HasilScreeningModel.get_latest(user_id)

    if not data:
        return jsonify({"message": "Belum ada screening"})

    return jsonify({
        "id": data[0],
        "user_id": data[1],
        "answers": json.loads(data[2]),
        "score": data[3],
        "risk_level": data[4],
        "description": data[5],
        "rekomendasi": json.loads(data[6]),
        "created_at": data[7]
    })


# ====== GET /api/screening/<id> ======
@hasilscreening_bp.route("/screening/<int:id>", methods=["GET"])
def get_by_id(id):
    data = HasilScreeningModel.get_by_id(id)

    return jsonify({
        "id": data[0],
        "user_id": data[1],
        "answers": json.loads(data[2]),
        "score": data[3],
        "risk_level": data[4],
        "description": data[5],
        "rekomendasi": json.loads(data[6]),
        "created_at": data[7]
    })


# ====== GET /api/screening ======
@hasilscreening_bp.route("/screening", methods=["GET"])
def get_all():
    datas = HasilScreeningModel.get_all()
    result = []

    for d in datas:
        result.append({
            "id": d[0],
            "user_id": d[1],
            "answers": json.loads(d[2]),
            "score": d[3],
            "risk_level": d[4],
            "description": d[5],
            "rekomendasi": json.loads(d[6]),
            "created_at": d[7]
        })

    return jsonify(result)
