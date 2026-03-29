import os
import time
from config import IGNORE_EXTENSIONS

def is_file_ready(path, wait_time=2):
    """Mengecek apakah ukuran file stabil (tanda download selesai)."""
    try:
        if not os.path.exists(path): return False
        size1 = os.path.getsize(path)
        time.sleep(wait_time)
        size2 = os.path.getsize(path)
        return size1 == size2 and size1 > 0
    except:
        return False

def get_unique_path(dest_path):
    base, ext = os.path.splitext(dest_path)
    counter = 1
    new_path = dest_path
    while os.path.exists(new_path):
        new_path = f"{base}_{counter}{ext}"
        counter += 1
    return new_path

def get_category(filename, file_types):
    name_lower = filename.lower()
    
    # Abaikan file sementara agar tidak masuk 'others' saat masih download
    if any(name_lower.endswith(ext) for ext in IGNORE_EXTENSIONS):
        return None 

    if filename.startswith("."):
        return "hidden"

    for category, extensions in file_types.items():
        if any(name_lower.endswith(ext) for ext in extensions):
            return category

    return "others"

processed_files = set()
MAX_HISTORY = 500 

def is_processed(path):
    return path in processed_files

def mark_processed(path):
    """Menyimpan riwayat file yang sukses dipindah agar tidak diproses ulang."""
    if len(processed_files) > MAX_HISTORY:
        processed_files.clear()
    processed_files.add(path)
