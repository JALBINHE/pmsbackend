from app.utils.database import get_db_connection

def create_table():
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        # Create calendar_events table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS calendar_events (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                title VARCHAR(255) NOT NULL,
                description TEXT,
                entry_type ENUM('event', 'holiday', 'task', 'week_off') DEFAULT 'event',
                start_time DATETIME NOT NULL,
                end_time DATETIME NOT NULL,
                all_day BOOLEAN DEFAULT FALSE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)
        conn.commit()
        print("Table calendar_events created successfully")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    create_table()
