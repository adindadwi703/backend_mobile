from config import get_db

class UserModel:

    @staticmethod
    def create_table():
        db = get_db()
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nama VARCHAR(100),
                email VARCHAR(100) UNIQUE,
                password VARCHAR(255)
            )
        """)
        db.commit()
        cursor.close()
        db.close()

    @staticmethod
    def register_user(nama, email, password):
        db = get_db()
        cursor = db.cursor()

        sql = "INSERT INTO users (nama, email, password) VALUES (%s, %s, %s)"
        val = (nama, email, password)

        cursor.execute(sql, val)
        db.commit()

        cursor.close()
        db.close()

        return True
    
    @staticmethod
    def login_user(email, password):
        db = get_db()
        cursor = db.cursor(dictionary=True)

        sql = "SELECT * FROM users WHERE email = %s AND password = %s"
        val = (email, password)

        cursor.execute(sql, val)
        user = cursor.fetchone()

        cursor.close()
        db.close()

        return user

