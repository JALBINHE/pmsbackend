import os
import re

files = [
    'migrate_hr.py',
    'migrate_activity.py',
    'migrate_worklogs.py',
    'migrate_proposals.py',
    'migrate_send_proposal.py'
]

for filename in files:
    if os.path.exists(filename):
        with open(filename, 'r') as f:
            content = f.read()
        
        # Replace connection strings
        content = re.sub(
            r'conn\s*=\s*mysql\.connector\.connect\s*\(\s*host=.*?,?\s*user=.*?,?\s*password=.*?,?\s*database=.*?\s*\)',
            r"conn = mysql.connector.connect(host=os.getenv('DB_HOST') or os.getenv('MYSQLHOST', 'localhost'), port=int(os.getenv('DB_PORT') or os.getenv('MYSQLPORT', 3306)), user=os.getenv('DB_USER') or os.getenv('MYSQLUSER', 'root'), password=os.getenv('DB_PASSWORD') or os.getenv('MYSQLPASSWORD', ''), database=os.getenv('DB_NAME') or os.getenv('MYSQLDATABASE', 'agencyflow'))",
            content,
            flags=re.DOTALL
        )
        
        # Handle cases where connection is split into variables (like migrate_hr.py)
        content = re.sub(r"DB_PASS\s*=\s*os\.getenv\('DB_PASSWORD',\s*'root'\)", r"DB_PASS = os.getenv('DB_PASSWORD', '')", content)
        content = re.sub(r"DB_NAME\s*=\s*os\.getenv\('DB_NAME',\s*'.*?'\)", r"DB_NAME = os.getenv('DB_NAME', 'agencyflow')", content)

        # Handle migrate_worklogs.py specifically
        content = re.sub(r"database=os\.getenv\('DB_NAME',\s*'kairaflow'\)", r"database=os.getenv('DB_NAME', 'agencyflow')", content)

        with open(filename, 'w') as f:
            f.write(content)
        print(f"Fixed {filename}")
