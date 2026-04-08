from app.utils.database import get_db_connection

def update_task_db():
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        
        # 1. Create task_participants table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS task_participants (
                task_id INT NOT NULL,
                user_id INT NOT NULL,
                added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (task_id, user_id),
                FOREIGN KEY (task_id) REFERENCES tasks(id) ON DELETE CASCADE,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)
        
        # 2. Create task_observers table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS task_observers (
                task_id INT NOT NULL,
                user_id INT NOT NULL,
                added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (task_id, user_id),
                FOREIGN KEY (task_id) REFERENCES tasks(id) ON DELETE CASCADE,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)
        
        # 3. Create task_messages table (for the full chat)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS task_messages (
                id INT AUTO_INCREMENT PRIMARY KEY,
                task_id INT NOT NULL,
                user_id INT NOT NULL,
                content TEXT,
                message_type ENUM('text', 'system', 'file') DEFAULT 'text',
                file_url VARCHAR(255),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (task_id) REFERENCES tasks(id) ON DELETE CASCADE,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)
        
        conn.commit()
        print("Task Chat tables created successfully")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    update_task_db()
