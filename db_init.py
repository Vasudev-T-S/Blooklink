import os
import mysql.connector

def get_connection():
    host = os.getenv("DB_HOST", "localhost")
    user = os.getenv("DB_USER", "root")
    password = os.getenv("DB_PASSWORD", "root@123")
    con = mysql.connector.connect(host=host, user=user, password=password)
    cu = con.cursor()
    cu.execute("CREATE DATABASE IF NOT EXISTS bloodlink")
    cu.execute("USE bloodlink")

    cu.execute("""
    CREATE TABLE IF NOT EXISTS users (
        username VARCHAR(50) PRIMARY KEY,
        password VARCHAR(50)
    )
    """)

    cu.execute("""
    CREATE TABLE IF NOT EXISTS donors (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(50),
        age INT,
        blood VARCHAR(5),
        contact VARCHAR(20),
        hcondition VARCHAR(100),
        latitude DOUBLE,
        longitude DOUBLE,
        password VARCHAR(50)
    )
    """)

    cu.execute("""
    CREATE TABLE IF NOT EXISTS messages (
        sender VARCHAR(50),
        receiver VARCHAR(50),
        message TEXT,
        date DATETIME
    )
    """)

    con.commit()
    return con, cu
