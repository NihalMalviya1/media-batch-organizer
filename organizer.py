import os
import shutil
from datetime import datetime

# File extensions categorized for video editing & media workflows
CATEGORIES = {
    "Videos": {".mp4", ".mov", ".mkv", ".avi", ".webm"},
    "Audio": {".mp3", ".wav", ".aac", ".flac", ".ogg"},
    "Images": {".png", ".jpg", ".jpeg", ".webp", ".tiff"},
    "Project_Files": {".drp", ".prproj", ".aep", ".blend"},
}

def organize_folder(target_dir):
    if not os.path.isdir(target_dir):
        print(f"Error: Directory '{target_dir}' not found.")
        return

    moved_count = 0

    for filename in os.listdir(target_dir):
        file_path = os.path.join(target_dir, filename)

        # Skip directories and hidden files
        if os.path.isdir(file_path) or filename.startswith("."):
            continue

        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        # Determine destination folder
        dest_folder = "Others"
        for category, extensions in CATEGORIES.items():
            if ext in extensions:
                dest_folder = category
                break

        dest_dir = os.path.join(target_dir, dest_folder)
        os.makedirs(dest_dir, exist_ok=True)

        # Prefix filename with modified date (YYYY-MM-DD) to prevent overwrites
        mod_time = os.path.getmtime(file_path)
        date_prefix = datetime.fromtimestamp(mod_time).strftime("%Y-%m-%d")
        new_name = f"{date_prefix}_{filename}"
        dest_path = os.path.join(dest_dir, new_name)

        shutil.move(file_path, dest_path)
        print(f"Moved: {filename} -> {dest_folder}/{new_name}")
        moved_count += 1

    print(f"\nDone! Organized {moved_count} file(s).")

if __name__ == "__main__":
    folder = input("Enter the full folder path to organize: ").strip().strip('"')
    organize_folder(folder)
