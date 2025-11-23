from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models
import datetime

# Ensure tables exist
models.Base.metadata.create_all(bind=engine)


def seed_data():
    db = SessionLocal()

    print("🌱 Seeding database with fake data...")

    # Fake Entry 1: A safe scan
    scan1 = models.ScanResult(
        target_ip="192.168.1.5",
        scan_data={"summary": "Safe", "open_ports": []},
        timestamp=datetime.datetime.now() - datetime.timedelta(days=1)  # Yesterday
    )

    # Fake Entry 2: A web server
    scan2 = models.ScanResult(
        target_ip="192.168.1.5",
        scan_data={"summary": "Web Server", "open_ports": [80, 443]},
        timestamp=datetime.datetime.now() - datetime.timedelta(hours=5)  # 5 hours ago
    )

    # Fake Entry 3: A vulnerable machine
    scan3 = models.ScanResult(
        target_ip="192.168.1.5",
        scan_data={"summary": "CRITICAL", "open_ports": [21, 22, 3389]},
        timestamp=datetime.datetime.now()  # Just now
    )

    # Add to database
    db.add(scan1)
    db.add(scan2)
    db.add(scan3)

    # Commit changes
    db.commit()
    print("✅ Success! Added 3 dummy records to security.db")

    db.close()


if __name__ == "__main__":
    seed_data()