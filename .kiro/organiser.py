# organizer.py

import shutil
import logging
import hashlib
from datetime import datetime
from pathlib import Path

from config import DOWNLOADS_DIR, FOLDERS, EXTENSION_MAP, SCREENSHOT_KEYWORDS, LOG_DIR, LOG_FILE


def setup_logging():
    """
    Initialize logging configuration for the Download Butler.
    
    Creates the log directory if it doesn't exist and configures logging
    to write to a file with timestamp, level, and message formatting.
    Logs the start of a new run.
    """
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )
    logging.info("==== Download Butler run started ====")


def get_category_for_file(file_path: Path) -> str:
    """
    Determine the category for a given file based on its name and extension.
    
    Order matters: screenshots are checked before generic images to ensure
    screenshot files are properly categorized even if they have common image extensions.
    
    Args:
        file_path: Path object representing the file to categorize
        
    Returns:
        str: Category name (e.g., 'screenshots', 'images', 'documents', 'others')
             Returns empty string for directories
    """
    name_lower = file_path.name.lower()
    suffix = file_path.suffix.lower()

    # Ignore directories
    if file_path.is_dir():
        return ""

    # Check screenshot by name patterns
    if any(keyword in name_lower for keyword in SCREENSHOT_KEYWORDS):
        return "screenshots"

    # Match by extension
    for category, extensions in EXTENSION_MAP.items():
        if suffix in extensions:
            return category

    # Fallback
    return "others"


def calculate_file_hash(file_path: Path, chunk_size: int = 8192) -> str:
    """
    Calculate SHA256 hash of a file for accurate duplicate detection.
    
    Reads the file in chunks to handle large files efficiently without
    loading the entire file into memory.
    
    Args:
        file_path: Path to the file to hash
        chunk_size: Size of chunks to read (default 8KB)
        
    Returns:
        str: Hexadecimal SHA256 hash of the file contents
    """
    sha256_hash = hashlib.sha256()
    
    try:
        with open(file_path, "rb") as f:
            # Read file in chunks to handle large files
            for chunk in iter(lambda: f.read(chunk_size), b""):
                sha256_hash.update(chunk)
        return sha256_hash.hexdigest()
    except Exception as e:
        logging.error(f"Error calculating hash for {file_path}: {e}")
        return ""


def are_files_identical(file1: Path, file2: Path) -> bool:
    """
    Check if two files are identical using multiple comparison methods.
    
    Uses a multi-stage approach for efficiency:
    1. Quick size comparison (fast)
    2. Hash comparison for same-sized files (accurate)
    
    Args:
        file1: Path to the first file
        file2: Path to the second file
        
    Returns:
        bool: True if files are identical, False otherwise
    """
    # Quick check: different sizes = different files
    if file1.stat().st_size != file2.stat().st_size:
        return False
    
    # Same size: compare file hashes for accuracy
    hash1 = calculate_file_hash(file1)
    hash2 = calculate_file_hash(file2)
    
    return hash1 == hash2 and hash1 != ""


def ensure_destination_folders(base_dir: Path) -> dict:
    """
    Create all required destination folders if they don't exist.
    
    Args:
        base_dir: Base directory where category folders should be created
        
    Returns:
        dict: Mapping of category names to their corresponding Path objects
    """
    dest_paths = {}
    for key, folder_name in FOLDERS.items():
        dest = base_dir / folder_name
        dest.mkdir(exist_ok=True)
        dest_paths[key] = dest
    return dest_paths


def prompt_for_duplicate_action(existing: Path, new_file: Path, is_identical: bool) -> str:
    """
    Prompt the user to decide how to handle a duplicate file.
    
    Displays information about both the existing and new file (name, size, and
    whether they are identical) and asks the user to choose an action.
    
    Args:
        existing: Path to the existing file in the destination
        new_file: Path to the new file being moved
        is_identical: Whether the files are byte-for-byte identical
        
    Returns:
        str: User's choice - 'k' (keep both/rename), 's' (skip), or 'd' (delete new file)
             Defaults to 's' if user presses Enter without input
    """
    print("\n" + "="*60)
    print("🔍 DUPLICATE DETECTED")
    print("="*60)
    
    existing_size = existing.stat().st_size
    new_size = new_file.stat().st_size
    
    # Format file sizes nicely
    def format_size(size_bytes):
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} TB"
    
    print(f"📁 Existing: {existing.name}")
    print(f"   Location: {existing.parent}")
    print(f"   Size: {format_size(existing_size)}")
    print(f"   Modified: {datetime.fromtimestamp(existing.stat().st_mtime).strftime('%Y-%m-%d %H:%M:%S')}")
    
    print(f"\n📄 New file: {new_file.name}")
    print(f"   Location: {new_file.parent}")
    print(f"   Size: {format_size(new_size)}")
    print(f"   Modified: {datetime.fromtimestamp(new_file.stat().st_mtime).strftime('%Y-%m-%d %H:%M:%S')}")
    
    if is_identical:
        print("\n✅ Files are IDENTICAL (same content)")
        print("   Recommendation: Delete new file to save space")
    else:
        print("\n⚠️  Files have DIFFERENT content (same name, different data)")
        print("   Recommendation: Keep both files")
    
    print("\n" + "="*60)

    while True:
        choice = input(
            "Choose action - [K]eep both, [S]kip, [D]elete new file (default: S): "
        ).strip().lower()

        if choice == "":
            return "s"
        if choice in {"k", "s", "d"}:
            return choice
        print("❌ Invalid choice. Please enter K, S, or D")


def handle_duplicate(dest_path: Path, src_file: Path, is_identical: bool) -> None:
    """
    Handle a duplicate file based on user input.
    
    Prompts the user for action and then:
    - Skips the file (leaves it in place)
    - Deletes the source file
    - Keeps both by renaming the new file with a '_copy{N}' suffix
    
    Args:
        dest_path: Path where the file would be moved (already exists)
        src_file: Path to the source file being moved
        is_identical: Whether the files are byte-for-byte identical
    """
    action = prompt_for_duplicate_action(dest_path, src_file, is_identical)

    if action == "s":
        status = "identical" if is_identical else "similar"
        logging.info(f"Skipped {status} file: {src_file.name}")
        print(f"⏭️  Skipped {src_file.name}")
        return

    if action == "d":
        src_file.unlink(missing_ok=True)
        status = "identical duplicate" if is_identical else "duplicate"
        logging.info(f"Deleted {status}: {src_file.name}")
        print(f"🗑️  Deleted {src_file.name}")
        return

    if action == "k":
        # Rename new file with suffix
        counter = 1
        new_name = f"{src_file.stem}_copy{counter}{src_file.suffix}"
        new_dest = dest_path.with_name(new_name)
        while new_dest.exists():
            counter += 1
            new_name = f"{src_file.stem}_copy{counter}{src_file.suffix}"
            new_dest = dest_path.with_name(new_name)

        shutil.move(str(src_file), str(new_dest))
        logging.info(
            f"Kept both files: renamed and moved {src_file.name} -> {new_dest.name}"
        )
        print(f"✅ Moved and renamed to {new_dest.name}")


def move_file(file_path: Path, category: str, dest_dirs: dict):
    """
    Move a single file to its appropriate destination folder.
    
    If the destination file already exists, uses hash-based comparison to
    determine if files are truly identical:
    - Identical content: prompts user (likely wants to delete duplicate)
    - Different content: prompts user (likely wants to keep both)
    
    Args:
        file_path: Path to the file to be moved
        category: Category name determining the destination folder
        dest_dirs: Dictionary mapping category names to destination Path objects
    """
    dest_dir = dest_dirs[category]
    dest_path = dest_dir / file_path.name

    if not dest_path.exists():
        shutil.move(str(file_path), str(dest_path))
        logging.info(f"Moved {file_path.name} -> {dest_dir.name}")
        print(f"📦 Moved {file_path.name} -> {dest_dir.name}")
        return

    # File with same name exists - check if content is identical
    logging.info(f"Checking for duplicate: {file_path.name}")
    is_identical = are_files_identical(dest_path, file_path)
    
    # Handle the duplicate with user input
    handle_duplicate(dest_path, file_path, is_identical)


def organize_downloads():
    """
    Main function to organize files in the downloads directory.
    
    Iterates through all files in the downloads directory, categorizes them,
    and moves them to appropriate subfolders. Skips directories that are
    part of the organization structure (category folders and log directory).
    Logs all operations and provides console feedback.
    """
    print(f"Download Butler is organizing {DOWNLOADS_DIR} ...")
    setup_logging()

    if not DOWNLOADS_DIR.exists():
        print(f"Error  Downloads directory {DOWNLOADS_DIR} does not exist")
        logging.error(f"Downloads directory not found  {DOWNLOADS_DIR}")
        return

    dest_dirs = ensure_destination_folders(DOWNLOADS_DIR)

    count_total = 0
    count_moved = 0

    for item in DOWNLOADS_DIR.iterdir():
        # Skip folders we created  logs and organized folders
        if item.is_dir():
            if item.name in FOLDERS.values() or item.name == LOG_DIR.name:
                continue

        if item.is_file():
            count_total += 1
            category = get_category_for_file(item)
            move_file(item, category, dest_dirs)
            count_moved += 1

    logging.info(
        f"Run complete  processed {count_total} items  moved or handled {count_moved}"
    )
    print("\nDone")
    print(f"Processed {count_total} items")
    print(f"Log saved at {LOG_FILE}")


if __name__ == "__main__":
    organize_downloads()
