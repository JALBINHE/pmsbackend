import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

try:
    conn = mysql.connector.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        port=int(os.getenv('DB_PORT', 3306)),
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', 'arunboy2003'),
        database=os.getenv('DB_NAME', 'pms')
    )
    cursor = conn.cursor()
    cursor.execute("SHOW TABLES;")
    tables = cursor.fetchall()
    print("Tables in DB:")
    for table in tables:
        print(table)
    cursor.close()
    conn.close()
except Exception as e:
    print(f"Error: {e}")
