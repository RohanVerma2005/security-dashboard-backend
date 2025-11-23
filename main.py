from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
import os
from fastapi.middleware.cors import CORSMiddleware

# Import our custom modules
import models
from database import SessionLocal, engine
from scanner import SystemScanner
import monitor
from crypto import CryptoManager
from sniffer import NetworkMonitor

# 1. Create the database tables automatically
models.Base.metadata.create_all(bind=engine)

# 2. Initialize Tools
app = FastAPI()

# NEW: Allow React to talk to Python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"], # Allow your React app
    allow_credentials=True,
    allow_methods=["*"], # Allow all methods (GET, POST, etc.)
    allow_headers=["*"],
)
scanner = SystemScanner()
crypto_engine = CryptoManager()
net_monitor = NetworkMonitor()


# --- DEPENDENCIES ---
def get_db():
    """Helper to get a database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# --- DATA MODELS (For Input) ---
class NoteRequest(BaseModel):
    title: str
    content: str


# --- API ENDPOINTS ---

@app.get("/")
def home():
    return {
        "message": "Security Dashboard Backend is Running",
        "endpoints": ["/api/scan", "/api/monitor/start", "/api/monitor/stop", "/api/notes"]
    }


# 1. SYSTEM SCANNER
@app.get("/api/scan")
def run_scan(db: Session = Depends(get_db)):
    """Scans the machine and SAVES the result to the database."""
    local_ip = scanner.get_local_ip()
    scan_data = scanner.scan_ports(local_ip)

    new_scan = models.ScanResult(
        target_ip=scan_data.get("target", "Unknown"),
        scan_data=scan_data
    )
    db.add(new_scan)
    db.commit()
    db.refresh(new_scan)
    return new_scan


# 2. FILE MONITOR (Ransomware Watchdog)
@app.get("/api/monitor/start")
def start_monitor():
    # Watch a "test_folder" inside the project directory
    path = os.path.join(os.getcwd(), "test_folder")

    success = monitor.start_monitoring(path)

    if success:
        return {"status": "Monitoring Started", "folder": path}
    else:
        return {"status": "Error: Monitor is already running"}


@app.get("/api/monitor/stop")
def stop_monitor():
    success = monitor.stop_monitoring()
    if success:
        return {"status": "Monitoring Stopped"}
    else:
        return {"status": "Error: Monitor was not running"}


# 3. SECURE VAULT (Encryption)
@app.post("/api/notes")
def add_note(note: NoteRequest, db: Session = Depends(get_db)):
    """Encrypts and saves a note."""
    # Encrypt the content using our CryptoManager
    secret_content = crypto_engine.encrypt(note.content)

    new_note = models.SecureNote(
        title=note.title,
        encrypted_content=secret_content
    )
    db.add(new_note)
    db.commit()
    return {"status": "Note encrypted and saved successfully!"}


@app.get("/api/notes")
def get_notes(db: Session = Depends(get_db)):
    """Fetches and DECRYPTS all notes."""
    notes = db.query(models.SecureNote).all()

    decrypted_list = []
    for note in notes:
        try:
            # Decrypt the gibberish back to text
            original_content = crypto_engine.decrypt(note.encrypted_content)
            decrypted_list.append({
                "id": note.id,
                "title": note.title,
                "content": original_content,
                "timestamp": note.timestamp
            })
        except Exception as e:
            decrypted_list.append({"id": note.id, "error": "Decryption failed", "details": str(e)})

    return decrypted_list

# 4. NETWORK TRAFFIC
@app.get("/api/network")
def get_network_stats():
    """Returns real-time traffic speed."""
    return net_monitor.get_current_speed()

# 5. GET FILE LOGS
@app.get("/api/monitor/logs")
def get_file_logs(db: Session = Depends(get_db)):
    """Fetches the last 20 file system events."""
    # Get the newest logs first
    logs = db.query(models.FileLog).order_by(models.FileLog.timestamp.desc()).limit(20).all()
    return logs


if __name__ == "__main__":
    import uvicorn

    # Running on port 8001 to avoid conflicts
    uvicorn.run(app, host="127.0.0.1", port=8000)