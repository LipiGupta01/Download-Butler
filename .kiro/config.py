# config.py

from pathlib import Path

# Default base folder  your Downloads
DOWNLOADS_DIR = Path.home() / "Downloads"

# Folder names inside Downloads
FOLDERS = {
    "images": "Images",
    "screenshots": "Screenshots",
    "documents": "Documents",
    "videos": "Videos",
    "music": "Music",
    "archives": "Compressed",
    "software": "Software",
    "code": "Code",
    "others": "Others",
    "duplicates": "Duplicates",
}

# File type mapping
EXTENSION_MAP = {
    "images": {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp"},
    "documents": {".pdf", ".doc", ".docx", ".ppt", ".pptx", ".txt", ".xlsx", ".csv"},
    "videos": {".mp4", ".mkv", ".avi", ".mov"},
    "music": {".mp3", ".wav", ".aac", ".flac"},
    "archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "software": {".exe", ".msi", ".iso"},
    "code": {
        ".py",
        ".cpp",
        ".c",
        ".java",
        ".js",
        ".ts",
        ".html",
        ".css",
        ".json",
        ".ipynb",
    },
}

# Screenshot name patterns  lowercased
SCREENSHOT_KEYWORDS = ["screenshot", "screen shot", "snip", "snipping", "img-"]

# Log folder
LOG_DIR = DOWNLOADS_DIR / "logs"
LOG_FILE = LOG_DIR / "download_butler.log"
