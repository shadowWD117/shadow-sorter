import os
import shutil
import time
from watchdog.events import FileSystemEventHandler
from config import BASE_DIR, FILE_TYPES
from utils import is_file_ready, get_unique_path, get_category, is_processed, mark_processed
from logger import log

class DownloadHandler(FileSystemEventHandler):
    def process(self, file_path):
        # 1. Validasi awal
        if not os.path.isfile(file_path) or is_processed(file_path):
            return

        filename = os.path.basename(file_path)
        
        # 2. Tentukan kategori (dan filter file temporary)
        category = get_category(filename, FILE_TYPES)
        if category is None: # File download yang belum selesai
            return

        # 3. Pastikan file benar-benar siap (sudah selesai ditulis)
        if not is_file_ready(file_path):
            return

        target_dir = os.path.join(BASE_DIR, category)
        os.makedirs(target_dir, exist_ok=True)
        destination = get_unique_path(os.path.join(target_dir, filename))

        try:
            # Berikan jeda sangat singkat agar sistem melepas lock file
            time.sleep(0.5)
            shutil.move(file_path, destination)
            mark_processed(file_path)
            log(f"SUCCESS: {filename} moved to {category}")
        except Exception as e:
            log(f"RETRY_NEEDED: {filename} is busy or error: {e}")

    def on_created(self, event):
        if not event.is_directory: self.process(event.src_path)

    def on_modified(self, event):
        # Browser sering mengubah file saat download selesai
        if not event.is_directory: self.process(event.src_path)
