import hashlib
from config import get_db


class UserModel:

    @staticmethod
    def create_table():
        db = get_db()
        cursor = db.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nama VARCHAR(100) NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                foto VARCHAR(255) DEFAULT NULL
            )
        """)

        db.commit()
        cursor.close()
        db.close()

    @staticmethod
    def register_user(nama, email, password):
        db = get_db()
        cursor = db.cursor()

        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        sql = "INSERT INTO users (nama, email, password) VALUES (%s, %s, %s)"
        cursor.execute(sql, (nama, email, hashed_password))
        db.commit()

        last_id = cursor.lastrowid
        cursor.close()
        db.close()
        return last_id

    @staticmethod
    def get_user_by_email(email):
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
        user = cursor.fetchone()
        cursor.close()
        db.close()
        return user

    @staticmethod
    def get_user_by_id(user_id):
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE id=%s", (user_id,))
        user = cursor.fetchone()
        cursor.close()
        db.close()
        return user

    @staticmethod
    def update_user(user_id, nama=None, email=None, foto=None):
        db = get_db()
        cursor = db.cursor()

        updates = []
        values = []

        if nama:
            updates.append("nama=%s")
            values.append(nama)
        if email:
            updates.append("email=%s")
            values.append(email)
        if foto:
            updates.append("foto=%s")
            values.append(foto)

        if not updates:
            cursor.close()
            db.close()
            return False

        sql = f"UPDATE users SET {', '.join(updates)} WHERE id=%s"
        values.append(user_id)

        cursor.execute(sql, tuple(values))
        db.commit()
        cursor.close()
        db.close()
        return True

    @staticmethod
    def verify_password(password_input, stored_password):
        hashed_input = hashlib.sha256(password_input.encode()).hexdigest()
        return hashed_input == stored_password

    @staticmethod
    def update_user_safe(user_id, nama=None, email=None, foto=None):
        db = get_db()
        cursor = db.cursor(dictionary=True)

        cursor.execute("SELECT * FROM users WHERE id=%s", (user_id,))
        user = cursor.fetchone()

        if not user:
            cursor.close()
            db.close()
            return False

        new_nama = nama if nama not in (None, "") else user["nama"]
        new_email = email if email not in (None, "") else user["email"]
        new_foto = foto if foto not in (None, "") else user["foto"]

        cursor.execute("""
            UPDATE users
            SET nama=%s, email=%s, foto=%s
            WHERE id=%s
        """, (new_nama, new_email, new_foto, user_id))

        db.commit()
        cursor.close()
        db.close()
        return True

    @staticmethod
    def delete_profile_photo(user_id):
        db = get_db()
        cursor = db.cursor(dictionary=True)

        cursor.execute("SELECT foto FROM users WHERE id=%s", (user_id,))
        user = cursor.fetchone()

        if not user or not user["foto"]:
            cursor.close()
            db.close()
            return False, None

        cursor.execute(
            "UPDATE users SET foto=NULL WHERE id=%s",
            (user_id,)
        )
        db.commit()

        filename = user["foto"]

        cursor.close()
        db.close()
        return True, filename

    @staticmethod
    def get_all_users():
        db = get_db()
        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT id, nama, email, foto
            FROM users
            ORDER BY id DESC
        """)

        users = cursor.fetchall()

        cursor.close()
        db.close()
        return users
