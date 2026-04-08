import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def migrate():
    try:
        conn = mysql.connector.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            port=int(os.getenv('DB_PORT', 3306)),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD', 'arunboy2003'),
            database=os.getenv('DB_NAME', 'pms')
        )
        cursor = conn.cursor()

        # Create salary_configs table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS salary_configs (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                base_salary DECIMAL(10, 2) DEFAULT 0.00,
                allowance DECIMAL(10, 2) DEFAULT 0.00,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                UNIQUE(user_id),
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            ) ENGINE=InnoDB;
        """)

        # Create salary_payments table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS salary_payments (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                amount DECIMAL(10, 2) NOT NULL,
                allowance DECIMAL(10, 2) DEFAULT 0.00,
                total DECIMAL(10, 2) NOT NULL,
                paid_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                month INT NOT NULL,
                year INT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            ) ENGINE=InnoDB;
        """)

        conn.commit()
        print("Salary tables created successfully.")
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    migrate()
