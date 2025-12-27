# models/berita_model.py
from config import get_db

class BeritaModel:

    @staticmethod
    def create_table():
        db = get_db()
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS berita (
                id_berita INT AUTO_INCREMENT PRIMARY KEY,
                judul VARCHAR(255) NOT NULL,
                deskripsi TEXT NOT NULL,
                gambar VARCHAR(255) NOT NULL,
                url VARCHAR(255) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        db.commit()
        cursor.close()
        db.close()

    @staticmethod
    def create_berita(judul, deskripsi, gambar, url):
        db = get_db()
        cursor = db.cursor()

        sql = """
            INSERT INTO berita (judul, deskripsi, gambar, url)
            VALUES (%s, %s, %s, %s)
        """
        val = (judul, deskripsi, gambar, url)

        cursor.execute(sql, val)
        db.commit()

        last_id = cursor.lastrowid
        cursor.close()
        db.close()
        return last_id

    @staticmethod
    def get_all_berita():
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM berita ORDER BY created_at DESC")
        rows = cursor.fetchall()
        cursor.close()
        db.close()
        return rows

    @staticmethod
    def get_berita_by_id(id_berita):
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM berita WHERE id_berita = %s", (id_berita,))
        row = cursor.fetchone()
        cursor.close()
        db.close()
        return row

    @staticmethod
    def update_berita(id_berita, judul, deskripsi, gambar, url):
        db = get_db()
        cursor = db.cursor()

        sql = """
            UPDATE berita
            SET judul = %s, deskripsi = %s, gambar = %s, url = %s
            WHERE id_berita = %s
        """
        val = (judul, deskripsi, gambar, url, id_berita)

        cursor.execute(sql, val)
        db.commit()

        affected = cursor.rowcount
        cursor.close()
        db.close()
        return affected > 0

    @staticmethod
    def delete_berita(id_berita):
        db = get_db()
        cursor = db.cursor()

        cursor.execute("DELETE FROM berita WHERE id_berita = %s", (id_berita,))
        db.commit()

        affected = cursor.rowcount
        cursor.close()
        db.close()
        return affected > 0