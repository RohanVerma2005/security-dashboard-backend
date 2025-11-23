from sqlalchemy import Column, Integer, String, JSON, DateTime
from database import Base
import datetime

class ScanResult(Base):
    __tablename__ = "scan_results"

    id = Column(Integer, primary_key=True, index=True)
    target_ip = Column(String, index=True)
    scan_data = Column(JSON)  # Stores the full list of open ports
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class FileLog(Base):
    __tablename__ = "file_logs"

    id = Column(Integer, primary_key=True, index=True)
    event_type = Column(String) # "Modified", "Created", "Deleted"
    file_path = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class SecureNote(Base):
    __tablename__ = "secure_notes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String) # e.g., "Facebook Password"
    encrypted_content = Column(String) # We will store gibberish here
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
