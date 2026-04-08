import mysql.connector
import os
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash

load_dotenv(override=True)

def update_pass(email, new_plain):
    hashed = generate_password_hash(new_plain, method='pbkdf2:sha256')
    try:
        conn = mysql.connector.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            port=int(os.getenv('DB_PORT', 3306)),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD', 'arunboy2003'),
            database=os.getenv('DB_NAME', 'pms')
        )
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET password = %s WHERE email = %s", (hashed, email))
        conn.commit()
        if cursor.rowcount > 0:
            print(f"Updated password for {email} to: {new_plain}")
        else:
            print(f"User {email} not found.")
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

update_pass('admin@agency.com', 'admin123')
update_pass('frank@agency.com', 'password123')
update_pass('emma@agency.com', 'password123')
