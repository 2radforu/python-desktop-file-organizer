import os
import shutil
import logging
from datetime import datetime
import json

# Setup professional logging to track exactly what the script does
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("file_manager.log"),
        logging.StreamHandler()
    ]
)

class SmartFileManager:
    def __init__(self, config_path="config.json"):
        """Initializes the manager with default folder mapping configurations."""
        self.config_path = config_path
        self.rules = self.load_config()

    def load_config(self):
        """Loads sorting rules from a JSON file, or creates defaults if missing."""
        default_rules = {
            "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
            "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
            "Audio_Video": [".mp4", ".mkv", ".avi", ".mp3", ".wav", ".flac"],
            "Archives": [".zip", ".tar", ".gz", ".rar", ".7z"],
            "Installers": [".exe", ".msi", ".dmg", ".pkg"]
        }
        
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, 'r') as f:
                    return json.load(f)
            except Exception as e:
                logging.error(f"Failed to load config file: {e}. Using defaults.")
        
        # Save default config if file doesn't exist
        try:
            with open(self.config_path, 'w') as f:
                json.dump(default_rules, f, indent=4)
        except Exception as e:
            logging.error(f"Could not save default config: {e}")
            
        return default_rules

    def sort_folder(self, target_dir):
        """Scans a directory and automatically sorts files into subfolders based on extension."""
        if not os.path.exists(target_dir):
            logging.error(f"Target directory does not exist: {target_dir}")
            return

        logging.info(f"Starting file sorting in: {target_dir}")
        moved_count = 0

        for item in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item)
            
            # Skip directories to avoid breaking existing folder structures
            if os.path.isdir(item_path):
                continue
                
            file_ext = os.path.splitext(item)[1].lower()
            destination_folder = "Others"

            # Find matching category for the file extension
            for folder_name, extensions in self.rules.items():
                if file_ext in extensions:
                    destination_folder = folder_name
                    break

            # Create destination folder if it doesn't exist
            dest_dir_path = os.path.join(target_dir, destination_folder)
            os.makedirs(dest_dir_path, exist_ok=True)

            # Prevent overwriting files with identical names
            dest_file_path = os.path.join(dest_dir_path, item)
            if os.path.exists(dest_file_path):
                base, ext = os.path.splitext(item)
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                dest_file_path = os.path.join(dest_dir_path, f"{base}_{timestamp}{ext}")

            try:
                shutil.move(item_path, dest_file_path)
                logging.info(f"Moved: {item} -> {destination_folder}/")
                moved_count += 1
            except Exception as e:
                logging.error(f"Error moving file {item}: {e}")

        logging.info(f"Sorting complete. Total files moved: {moved_count}")

    def backup_directory(self, source_dir, backup_dest):
        """Creates a timestamped compressed ZIP archive backup of a directory."""
        if not os.path.exists(source_dir):
            logging.error(f"Source directory for backup does not exist: {source_dir}")
            return

        os.makedirs(backup_dest, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        folder_name = os.path.basename(os.path.normpath(source_dir))
        archive_name = os.path.join(backup_dest, f"{folder_name}_backup_{timestamp}")

        try:
            logging.info(f"Creating backup for: {source_dir}")
            # Creates a .zip archive automatically
            actual_archive_path = shutil.make_archive(archive_name, 'zip', source_dir)
            logging.info(f"Backup successfully created at: {actual_archive_path}")
        except Exception as e:
            logging.error(f"Backup failed: {e}")

if __name__ == "__main__":
    # --- Quick Demo Settings ---
    # Replace these paths with paths on your local machine to test the code
    TARGET_DOWNLOADS_FOLDER = "./TestDownloads"
    BACKUP_DESTINATION_FOLDER = "./MyBackups"

    # Create dummy testing directories if they don't exist
    os.makedirs(TARGET_DOWNLOADS_FOLDER, exist_ok=True)

    # Initialize the utility tool
    manager = SmartFileManager()

    # Step 1: Clean and organize a messy folder
    manager.sort_folder(TARGET_DOWNLOADS_FOLDER)

    # Step 2: Back up the freshly organized folder
    manager.backup_directory(TARGET_DOWNLOADS_FOLDER, BACKUP_DESTINATION_FOLDER)
