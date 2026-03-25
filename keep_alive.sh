#!/bin/bash
# Jalankan di Termux dengan: bash keep_alive.sh

# Beri waktu sistem untuk mount storage setelah boot
sleep 10

while true; do
    if pgrep -f "python sorter.py" > /dev/null
    then
        # Sorter hidup, tidak perlu tindakan
        clear
        echo "Shadow Sorter is active..."
    else
        echo "Sorter died or not started. Launching..."
        # Pastikan kita di direktori yang benar
        python sorter.py &
    fi
    sleep 60 
done
