Shadow Sorter (Automated Download Manager)

Shadow Sorter is a Python-based automation system designed to monitor the /Download folder on Android devices (via Termux) in real-time. The system automatically categorizes and moves newly downloaded files into destination folders based on their extensions, ensuring storage stays clean and organized.

🛠️ Main Features

Real-time Monitoring:
Uses the watchdog library to instantly detect new files.

Initial Manual Scan:
Scans existing files in the Download folder when the application is first launched.

Anti-Corrupt Logic:
Waits until file writing (download process) is fully completed before moving files.

Smart Categorization:
Supports multiple categories (Images, Videos, 3D Models, Scripts, etc.).

Auto-Unique Naming:
If a file with the same name already exists in the destination folder, the system automatically renames it to prevent overwriting.

24/7 Keep-Alive:
Bash script ensures the Python sorter keeps running even if killed by the Android system.

Auto-Cleanup Log:
Limits log file size to a maximum of 500 KB to prevent storage overload.

Project Structure

sorter.py
Main entry point. Runs manual scan and starts the Observer.

handler.py
Contains core logic for file moving and file system event handling.

config.py
Configuration file for main folders, file categories, and ignored extensions.

utils.py
Helper functions for file validation, categorization, and duplicate checking.

logger.py
Manages system activity logging into log.txt with log rotation.

keep_alive.sh
Shell script to ensure sorter.py stays active every minute.

⚙️ Configuration (config.py)

You can add new categories or extensions in the FILE_TYPES variable:

FILE_TYPES = {
    "images": [".jpg", ".png", ".jpeg", ...],
    "3d_models": [".obj", ".gltf", ".glb", ...],  # Very useful for Prisma 3D assets
    "scripts": [".py", ".js", ".json", ...]       # For your game development projects
}

IGNORE_EXTENSIONS:
List of temporary browser files (like .crdownload) that will be ignored until downloads are complete.

🚀 Installation & Usage in Termux

1. Environment Setup
Make sure Python and required libraries are installed:

pkg install python
pkg install termux-api
pip install watchdog

2. Grant Storage Permission
Run this command so Termux can access the Download folder:

termux-setup-storage

3. How to Run
Use keep_alive.sh to keep the system running in the background:

bash keep_alive.sh

🔒 Auto-Start Setup (Termux:Boot)

To run automatically when the phone is turned on (after reboot):

1. Install Termux:Boot from F-Droid.
2. Create boot folder: mkdir -p ~/.termux/boot
3. Create startup script: nano ~/.termux/boot/start-sorter.sh
4. Fill with:

#!/data/data/com.termux/files/usr/bin/sh
termux-wake-lock
cd /path/to/your/project/folder
bash keep_alive.sh &

5. Grant execution permission:
chmod +x ~/.termux/boot/start-sorter.sh

📝 Important Notes

Wake Lock:
Always ensure termux-wake-lock is active so the CPU does not enter sleep mode.

Log Monitoring:
If issues occur, check log.txt for details on file movement failures.

Memory Limit:
The system automatically resets processing history after 500 files to keep RAM usage low.
