import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv(override=True)

try:
    conn = mysql.connector.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        port=int(os.getenv('DB_PORT', 3306)),
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', 'arunboy2003'),
        database=os.getenv('DB_NAME', 'pms')
    )
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, name, email, role FROM users")
    users = cursor.fetchall()
    print("--- USERS IN DATABASE ---")
    for u in users:
        print(f"ID: {u['id']} | Name: {u['name']} | Email: {u['email']} | Role: {u['role']}")
    print("-------------------------")
    cursor.close()
    conn.close()
except Exception as e:
    print(f"Error: {e}")
