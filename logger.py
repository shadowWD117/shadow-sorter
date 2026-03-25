import os

LOG_FILE = "log.txt"
MAX_LOG_SIZE = 1024 * 500 # 500 KB

def log(message):
    # Cek ukuran file, jika terlalu besar, hapus dan mulai baru
    if os.path.exists(LOG_FILE) and os.path.getsize(LOG_FILE) > MAX_LOG_SIZE:
        os.remove(LOG_FILE)
        
    with open(LOG_FILE, "a") as f:
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{timestamp}] {message}\n")
    print(message)
import time # Diperlukan untuk timestamp
