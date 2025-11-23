import sqlite3

# Connect to the database file
connection = sqlite3.connect("security.db")
cursor = connection.cursor()

# Fetch all rows from the table
cursor.execute("SELECT id, timestamp, target_ip FROM scan_results")
rows = cursor.fetchall()

print("\n--- SCAN HISTORY ---")
if not rows:
    print("Database is empty! Run a scan first.")
else:
    for row in rows:
        print(f"ID: {row[0]} | Time: {row[1]} | IP: {row[2]}")

connection.close()