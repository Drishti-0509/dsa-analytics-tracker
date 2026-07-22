import sqlite3

conn = sqlite3.connect("dsa_tracker.db")
cur = conn.cursor()

# Get problem details from user
title = input("Enter problem title: ")
topic = input("Enter topic (e.g., Arrays, Trees, Graphs): ")
difficulty = input("Enter difficulty (Easy/Medium/Hard): ")
date_solved = input("Enter date solved (YYYY-MM-DD): ")
time_taken = int(input("Enter time taken (in minutes): "))

cur.execute("""
INSERT INTO problems (title, topic, difficulty, date_solved, time_taken_mins)
VALUES (?, ?, ?, ?, ?)
""", (title, topic, difficulty, date_solved, time_taken))

conn.commit()
conn.close()
print("Problem logged successfully!")