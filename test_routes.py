import requests
try:
    r = requests.get('http://localhost:5000/api/atest')
    print(f"atest: {r.status_code} {r.json()}")
    r2 = requests.get('http://localhost:5000/api/announcements')
    print(f"announcements: {r2.status_code}")
except Exception as e:
    print(f"Error: {e}")
