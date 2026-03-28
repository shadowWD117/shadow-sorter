#!/bin/bash
# Beri waktu sistem untuk mount storage
sleep 20

# Tentukan direktori project (Pastikan ini sesuai hasil 'pwd' kamu)
PROJECT_DIR="/sdcard/Download/auto-sorter" 
PYTHON_EXECUTABLE="python"

cd "$PROJECT_DIR" || exit

while true; do
    # Cek apakah sorter.py sedang berjalan
    # Kita gunakan pgrep -f untuk mencocokkan nama file script
    if pgrep -f "sorter.py" > /dev/null
    then
        clear
        echo "Shadow Sorter is active..."
        echo "Monitoring: $PROJECT_DIR"
    else
        echo "Sorter died or not started. Launching..."
        # Jalankan sorter dan buang log error ke file khusus untuk audit
        $PYTHON_EXECUTABLE sorter.py >> boot_error.log 2>&1 &
    fi
    sleep 60
done
