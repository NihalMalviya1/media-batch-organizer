# Media Batch Organizer

A lightweight Python CLI utility that automatically sorts messy project folders into categorized subdirectories (`Videos`, `Audio`, `Images`, `Project_Files`, and `Others`) and prefixes files with their modification date (`YYYY-MM-DD`) to prevent naming conflicts.

## Features
- Zero external dependencies (uses Python's built-in `os`, `shutil`, and `datetime` modules)
- Automatic date-prefixing to avoid accidental overwrites
- Supports common video, audio, image, and editing project formats

## Usage
1. Ensure Python 3.8+ is installed.
2. Run the script in your terminal:
   ```bash
   python organizer.py
   ```
3. Paste the path to the folder you want to organize when prompted.
