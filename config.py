import mysql.connector

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",        # ubah jika password ada
        password="",        # ubah jika memakai password
        database="breathup" # nama database di phpMyAdmin
    )
