# models/rujukan_model.py
from config import get_db

class RujukanModel:

    @staticmethod
    def create_table():
        db = get_db()
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS rujukan (
                id_rujukan INT AUTO_INCREMENT PRIMARY KEY,
                nama_rs VARCHAR(255) NOT NULL,
                gambar VARCHAR(255) NOT NULL,
                maps_url VARCHAR(255) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        db.commit()
        cursor.close()
        db.close()

    @staticmethod
    def create_rujukan(nama_rs, gambar, maps_url):
        db = get_db()
        cursor = db.cursor()

        sql = """
            INSERT INTO rujukan (nama_rs, gambar, maps_url)
            VALUES (%s, %s, %s)
        """
        val = (nama_rs, gambar, maps_url)

        cursor.execute(sql, val)
        db.commit()

        last_id = cursor.lastrowid
        cursor.close()
        db.close()
        return last_id

    @staticmethod
    def get_all_rujukan():
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM rujukan ORDER BY created_at DESC")
        rows = cursor.fetchall()
        cursor.close()
        db.close()
        return rows

    @staticmethod
    def get_rujukan_by_id(id_rujukan):
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM rujukan WHERE id_rujukan = %s", (id_rujukan,))
        row = cursor.fetchone()
        cursor.close()
        db.close()
        return row

    @staticmethod
    def update_rujukan(id_rujukan, nama_rs, gambar, maps_url):
        db = get_db()
        cursor = db.cursor()

        sql = """
            UPDATE rujukan
            SET nama_rs = %s, gambar = %s, maps_url = %s
            WHERE id_rujukan = %s
        """
        val = (nama_rs, gambar, maps_url, id_rujukan)

        cursor.execute(sql, val)
        db.commit()

        affected = cursor.rowcount
        cursor.close()
        db.close()
        return affected > 0

    @staticmethod
    def delete_rujukan(id_rujukan):
        db = get_db()
        cursor = db.cursor()
        cursor.execute("DELETE FROM rujukan WHERE id_rujukan = %s", (id_rujukan,))
        db.commit()

        affected = cursor.rowcount
        cursor.close()
        db.close()
        return affected > 0
