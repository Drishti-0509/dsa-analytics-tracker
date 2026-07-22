import sqlite3

conn = sqlite3.connect("dsa_tracker.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS topics (
    topic_name VARCHAR(100) PRIMARY KEY,
    total_problems INTEGER
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS problems (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(255) NOT NULL,
    topic VARCHAR(100),
    difficulty VARCHAR(20),
    date_solved DATE,
    time_taken_mins INTEGER,
    github_url VARCHAR(255),
    FOREIGN KEY (topic) REFERENCES topics(topic_name)
)
""")

conn.commit()
conn.close()
print("Database and tables created successfully!")