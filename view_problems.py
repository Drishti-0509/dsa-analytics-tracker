import sqlite3

conn = sqlite3.connect("dsa_tracker.db")
cur = conn.cursor()

cur.execute("SELECT * FROM problems")
rows = cur.fetchall()

for row in rows:
    print(row)

conn.close()