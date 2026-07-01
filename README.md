# Smart File Organizer & Automated Backup Utility

A production-grade Python automation tool designed to clean cluttered directories (like your Downloads folder) and generate secure, timestamped compressed archives for daily backups.

## Key Features
- **Extensible Rules Engine:** Uses a localized `config.json` file allowing users to customize file categorization effortlessly.
- **Collision Resistance:** Automatically appends unique timestamps to conflicting file names to ensure data is never accidentally overwritten.
- **Robust Error Handling:** Uses integrated file-system logging (`file_manager.log`) to log operations and graceful execution failures without crashing.
- **Archive Compression:** Bundles targeted folder pathways into `.zip` files for low-footprint backups.

## Getting Started
1. Run the script once to automatically generate your custom sorting rules file:
   ```bash
   python file_manager.py
   ```
2. Modify `config.json` if you need to add custom file extensions or change destination folder names.
3. Update the `TARGET_DOWNLOADS_FOLDER` path inside the script code to point to your target directory.
