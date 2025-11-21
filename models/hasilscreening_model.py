import sqlite3
from datetime import datetime

class HasilScreeningModel:

    @staticmethod
    def create_table():
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS hasil_screening (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tanggal TEXT,
                score INTEGER,
                risk_level TEXT,
                deskripsi TEXT,
                rekomendasi TEXT
            )
        """)

        conn.commit()
        conn.close()

    @staticmethod
    def hitung_resiko(data):
        # Data 1 dan 0
        score = (
            data.get("batuk_lama", 0)
            + data.get("bb_turun", 0)
            + data.get("demam_malam", 0)
            + data.get("keringat_malam", 0)
            + data.get("nafsu_makan_turun", 0)
            + data.get("kontak_tb", 0)
        )

        if score >= 4:
            risk = "Tinggi"
        elif score >= 2:
            risk = "Sedang"
        else:
            risk = "Rendah"

        return score, risk

    @staticmethod
    def rekomendasi(risk):
        if risk == "Rendah":
            return [
                "Tetap jaga pola hidup sehat",
                "Pantau gejala selama 7 hari",
                "Periksa jika gejala makin berat"
            ]
        elif risk == "Sedang":
            return [
                "Gunakan masker ketika beraktivitas",
                "Kurangi aktivitas berat",
                "Segera periksa dahak ke Puskesmas"
            ]
        else:
            return [
                "Segera periksa ke Puskesmas/Hospital",
                "Lakukan rontgen paru jika diminta dokter",
                "Isolasi sementara untuk mencegah penularan"
            ]

    @staticmethod
    def simpan(score, risk, deskripsi, rekomendasi):
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO hasil_screening (tanggal, score, risk_level, deskripsi, rekomendasi)
            VALUES (?, ?, ?, ?, ?)
        """, (
            datetime.now().strftime("%Y-%m-%d %H:%M"),
            score,
            risk,
            deskripsi,
            "|".join(rekomendasi)
        ))

        conn.commit()
        conn.close()

    @staticmethod
    def get_latest():
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM hasil_screening ORDER BY id DESC LIMIT 1")
        row = cursor.fetchone()

        conn.close()

        if not row:
            return None

        return {
            "id": row[0],
            "tanggal": row[1],
            "score": row[2],
            "risk_level": row[3],
            "deskripsi": row[4],
            "rekomendasi": row[5].split("|")
        }

    @staticmethod
    def get_by_id(id):
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM hasil_screening WHERE id=?", (id,))
        row = cursor.fetchone()

        conn.close()

        if not row:
            return None

        return {
            "id": row[0],
            "tanggal": row[1],
            "score": row[2],
            "risk_level": row[3],
            "deskripsi": row[4],
            "rekomendasi": row[5].split("|")
        }
