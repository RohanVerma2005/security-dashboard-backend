from sqlalchemy import create_engine, text

# Connect to your database file
engine = create_engine("sqlite:///./security.db")

with engine.connect() as connection:
    # Run a raw SQL query to get all data
    result = connection.execute(text("SELECT * FROM scan_results"))

    print("--- DATABASE CONTENTS ---")
    for row in result:
        print(f"ID: {row.id} | Time: {row.timestamp} | IP: {row.target_ip}")
        print("-" * 30)