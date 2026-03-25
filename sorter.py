import os
import time
from watchdog.observers import Observer

from config import BASE_DIR
from handler import DownloadHandler
from logger import log

def manual_scan(handler):
    log("=== STARTING MANUAL SCAN ===")
    for file in os.listdir(BASE_DIR):
        full_path = os.path.join(BASE_DIR, file)
        # Hanya proses file, abaikan folder kategori yang sudah ada
        if os.path.isfile(full_path):
            handler.process(full_path)
    log("=== MANUAL SCAN FINISHED ===")

if __name__ == "__main__":
    event_handler = DownloadHandler()
    
    # 1. Bersihkan file lama yang sudah ada di folder Download
    manual_scan(event_handler)

    # 2. Mulai monitoring untuk file baru
    observer = Observer()
    observer.schedule(event_handler, BASE_DIR, recursive=False)
    observer.start()

    log("=== AUTO SORTER RUNNING ===")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        log("=== STOPPED ===")

    observer.join()
