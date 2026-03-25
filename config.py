BASE_DIR = "/storage/emulated/0/Download"

FILE_TYPES = {
    "images": [".jpg", ".png", ".jpeg", ".webp", ".gif", ".svg"],
    "videos": [".mp4", ".mkv", ".avi", ".mov"],
    "musics":[".mp3", ".ogg", ".wav", ",flac", ".m4a"],
    "3d_models":[".obj", ".gltf", ".stl", ".glb", ".fbx", ".blend"],
    "documents": [".pdf", ".txt", ".docx", ".xlsx", ".pptx", ".csv"],
    "archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".mcpack"],
    "apps": [".apk", ".xapk"],
    "scripts": [".py", ".js", ".html", ".css", ".json"]
}

# File yang HARUS diabaikan karena masih dalam proses download
IGNORE_EXTENSIONS = [".crdownload", ".part", ".tmp", ".download", ".opdownload"]

SPECIAL_FOLDERS = {
    "hidden": "hidden",
    "unknown": "others"
}
