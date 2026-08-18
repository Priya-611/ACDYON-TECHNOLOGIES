import requests
import sqlite3
import time
import random

URL = "https://remoteok.com/api"
HEADERS = {"User-Agent": "Mozilla/5.0"}


conn = sqlite3.connect("jobs.db")
conn.execute("CREATE TABLE IF NOT EXISTS jobs (id TEXT PRIMARY KEY, company TEXT, position TEXT, location TEXT)")

data = []
for attempt in range(3):
    try:
        r = requests.get(URL, headers=HEADERS, timeout=10)
        r.raise_for_status()
        data = r.json()
        break
    except Exception as e:
        print("failed, retrying:", e)
        time.sleep(2 * (attempt + 1))


for job in data[1:]:
    if not job.get("id"):
        continue
    conn.execute(
        "INSERT OR IGNORE INTO jobs VALUES (?, ?, ?, ?)",
        (str(job.get("id")), job.get("company", ""), job.get("position", ""), job.get("location", "")),
    )
    time.sleep(random.uniform(0.2, 0.5))  

conn.commit()
conn.close()
print("done")
