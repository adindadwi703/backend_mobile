# models/screening_model.py
from config import get_db
import json

class ScreeningModel:

    @staticmethod
    def create_table():
        db = get_db()
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS screening (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nama VARCHAR(255),
                usia INT,
                jenis_kelamin VARCHAR(50),
                riwayat TEXT,
                jawaban TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        db.commit()
        cursor.close()
        db.close()

    @staticmethod
    def create_screening(nama, usia, jenis_kelamin, riwayat, jawaban):
        """
        jawaban: bisa berupa dict atau string; kita simpan sebagai JSON string
        """
        db = get_db()
        cursor = db.cursor()

        # Pastikan jawaban disimpan sebagai JSON string
        if isinstance(jawaban, dict):
            jawaban_text = json.dumps(jawaban)
        else:
            jawaban_text = str(jawaban)

        sql = """
            INSERT INTO screening (nama, usia, jenis_kelamin, riwayat, jawaban)
            VALUES (%s, %s, %s, %s, %s)
        """
        val = (nama, usia, jenis_kelamin, riwayat, jawaban_text)

        cursor.execute(sql, val)
        db.commit()

        last_id = cursor.lastrowid
        cursor.close()
        db.close()
        return last_id

    @staticmethod
    def get_all_screening():
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM screening ORDER BY created_at DESC")
        rows = cursor.fetchall()
        cursor.close()
        db.close()

        # parse jawaban JSON kembali ke dict
        for r in rows:
            try:
                r["jawaban"] = json.loads(r["jawaban"]) if r.get("jawaban") else None
            except Exception:
                r["jawaban"] = r.get("jawaban")
        return rows

    @staticmethod
    def get_screening_by_id(screening_id):
        db = get_db()
        cursor = db.cursor(dictionary=True)

        cursor.execute("SELECT * FROM screening WHERE id = %s", (screening_id,))
        row = cursor.fetchone()

        cursor.close()
        db.close()

        if not row:
            return None

        # Parse jawaban JSON
        try:
            row["jawaban"] = json.loads(row["jawaban"]) if row.get("jawaban") else None
        except:
            pass

        return row
