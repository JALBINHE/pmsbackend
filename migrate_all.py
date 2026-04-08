import mysql.connector
import os
import sys
from dotenv import load_dotenv

# Load .env
load_dotenv()

DB_HOST = os.getenv('DB_HOST') or os.getenv('MYSQLHOST', 'localhost')
DB_PORT = int(os.getenv('DB_PORT') or os.getenv('MYSQLPORT', 3306))
DB_USER = os.getenv('DB_USER') or os.getenv('MYSQLUSER', 'root')
DB_PASS = os.getenv('DB_PASSWORD') or os.getenv('MYSQLPASSWORD', '')
DB_NAME = os.getenv('DB_NAME') or os.getenv('MYSQLDATABASE', 'sweety')

def get_connection(include_db=True):
    params = {
        'host': DB_HOST,
        'port': DB_PORT,
        'user': DB_USER,
        'password': DB_PASS,
    }
    if include_db:
        params['database'] = DB_NAME
    return mysql.connector.connect(**params)

def create_db_if_not_exists():
    conn = get_connection(include_db=False)
    cursor = conn.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
    print(f"Database {DB_NAME} ensured.")
    cursor.close()
    conn.close()

def run_migration_file(filename):
    print(f"\n>>> Running {filename}...")
    # We'll read the file and execute its SQL-like commands or just import it if we could, 
    # but since they all have their own connection logic, it's better to just run them as subprocesses 
    # OR better yet, since I am an AI, I can just extract their logic here.
    # However, running them as subprocesses with environment variables set is cleaner.
    import subprocess
    env = os.environ.copy()
    env['DB_NAME'] = DB_NAME
    env['DB_PORT'] = str(DB_PORT)
    env['DB_USER'] = DB_USER
    env['DB_PASSWORD'] = DB_PASS
    env['DB_HOST'] = DB_HOST
    
    result = subprocess.run([sys.executable, filename], env=env, capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print(f"Errors in {filename}:", result.stderr)

if __name__ == "__main__":
    create_db_if_not_exists()
    
    migrations = [
        'migrate.py',
        'migrate_hr.py',
        'migrate_activity.py',
        'migrate_proposals.py',
        'migrate_notifications.py',
        'migrate_salary.py',
        'migrate_worklogs.py',
        'migrate_send_proposal.py',
        'seed_employees.py'
    ]
    
    for m in migrations:
        if os.path.exists(m):
            run_migration_file(m)
        else:
            print(f"Skipping {m} (not found)")

    print("\nAll migrations completed.")
