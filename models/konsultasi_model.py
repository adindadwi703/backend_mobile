# models/konsultasi_model.py
from config import get_db

class KonsultasiModel:

    @staticmethod
    def create_table():
        db = get_db()
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS konsultasi (
                id_konsultasi INT AUTO_INCREMENT PRIMARY KEY,
                nama_dokter VARCHAR(255) NOT NULL,
                gambar VARCHAR(255) NOT NULL,
                nomor_wa VARCHAR(30) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        db.commit()
        cursor.close()
        db.close()

    @staticmethod
    def create_konsultasi(nama_dokter, gambar, nomor_wa):
        db = get_db()
        cursor = db.cursor()

        sql = """
            INSERT INTO konsultasi (nama_dokter, gambar, nomor_wa)
            VALUES (%s, %s, %s)
        """
        val = (nama_dokter, gambar, nomor_wa)

        cursor.execute(sql, val)
        db.commit()

        last_id = cursor.lastrowid
        cursor.close()
        db.close()
        return last_id

    @staticmethod
    def get_all_konsultasi():
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM konsultasi ORDER BY created_at DESC")
        rows = cursor.fetchall()
        cursor.close()
        db.close()
        return rows

    @staticmethod
    def get_konsultasi_by_id(id_konsultasi):
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM konsultasi WHERE id_konsultasi = %s", (id_konsultasi,))
        row = cursor.fetchone()
        cursor.close()
        db.close()
        return row

    @staticmethod
    def update_konsultasi(id_konsultasi, nama_dokter, gambar, nomor_wa):
        db = get_db()
        cursor = db.cursor()

        sql = """
            UPDATE konsultasi
            SET nama_dokter = %s, gambar = %s, nomor_wa = %s
            WHERE id_konsultasi = %s
        """
        val = (nama_dokter, gambar, nomor_wa, id_konsultasi)

        cursor.execute(sql, val)
        db.commit()

        affected = cursor.rowcount
        cursor.close()
        db.close()
        return affected > 0

    @staticmethod
    def delete_konsultasi(id_konsultasi):
        db = get_db()
        cursor = db.cursor()
        cursor.execute("DELETE FROM konsultasi WHERE id_konsultasi = %s", (id_konsultasi,))
        db.commit()

        affected = cursor.rowcount
        cursor.close()
        db.close()
        return affected > 0
