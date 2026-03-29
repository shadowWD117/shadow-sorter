import os
import shutil
import time
from watchdog.events import FileSystemEventHandler
from config import BASE_DIR, FILE_TYPES
from utils import is_file_ready, get_unique_path, get_category, is_processed, mark_processed
from logger import log

class DownloadHandler(FileSystemEventHandler):
    def process(self, file_path):
        # 1. Validasi awal: pastikan file ada dan belum sukses diproses sebelumnya
        if not os.path.isfile(file_path) or is_processed(file_path):
            return

        filename = os.path.basename(file_path)
        
        # 2. Tentukan kategori
        category = get_category(filename, FILE_TYPES)
        if category is None: # Ini adalah file sementara (browser download)
            return

        # 3. Pastikan file sudah berhenti ditulis (selesai download)
        if not is_file_ready(file_path):
            return

        target_dir = os.path.join(BASE_DIR, category)
        os.makedirs(target_dir, exist_ok=True)
        destination = get_unique_path(os.path.join(target_dir, filename))

        try:
            # Jeda 1 detik agar sistem Android melepas file lock sepenuhnya
            time.sleep(1.0)
            shutil.move(file_path, destination)
            mark_processed(file_path) # Tandai sukses hanya setelah berhasil dipindah
            log(f"SUCCESS: {filename} moved to {category}")
        except Exception as e:
            log(f"RETRY_NEEDED: {filename} is busy or error: {e}")

    def on_created(self, event):
        if not event.is_directory: self.process(event.src_path)

    def on_modified(self, event):
        if not event.is_directory: self.process(event.src_path)

    # VITAL: Menangkap momen saat file .crdownload berubah menjadi file asli
    def on_moved(self, event):
        if not event.is_directory:
            log(f"DETECTED COMPLETION: {os.path.basename(event.dest_path)}")
            self.process(event.dest_path)
