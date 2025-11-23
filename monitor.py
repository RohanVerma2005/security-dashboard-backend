import time
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models

models.Base.metadata.create_all(bind=engine)


class RansomwareHandler(FileSystemEventHandler):
    def log_to_db(self, event_type, path):
        db: Session = SessionLocal()
        try:
            new_log = models.FileLog(event_type=event_type, file_path=path)
            db.add(new_log)
            db.commit()
            print(f"💾 LOGGED: {event_type} -> {path}")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            db.close()

    def on_modified(self, event):
        if not event.is_directory:
            self.log_to_db("Modified", event.src_path)

    def on_created(self, event):
        if not event.is_directory:
            self.log_to_db("Created", event.src_path)

    def on_deleted(self, event):
        if not event.is_directory:
            self.log_to_db("Deleted", event.src_path)


# --- NEW CONTROL LOGIC ---
observer = None  # Global variable to keep track of the background process


def start_monitoring(path_to_watch):
    global observer

    # Prevent starting it twice
    if observer and observer.is_alive():
        return False

        # Create the folder if it doesn't exist
    if not os.path.exists(path_to_watch):
        os.makedirs(path_to_watch)

    event_handler = RansomwareHandler()
    observer = Observer()
    observer.schedule(event_handler, path=path_to_watch, recursive=True)

    # This starts the thread in the background and lets Python keep moving
    observer.start()
    print(f"✅ MONITOR STARTED on: {path_to_watch}")
    return True


def stop_monitoring():
    global observer
    if observer and observer.is_alive():
        observer.stop()
        observer.join()
        print("🛑 MONITOR STOPPED")
        return True
    return False