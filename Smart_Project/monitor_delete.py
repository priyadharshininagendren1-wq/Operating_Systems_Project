import os
import time
import shutil

WATCH_FOLDER = os.getcwd()
BACKUP_DIR = os.path.expanduser("~/secure_backup")

previous_files = set(os.listdir(WATCH_FOLDER))

print("Monitoring deletions...")

while True:
    current_files = set(os.listdir(WATCH_FOLDER))

    deleted = previous_files - current_files

    for file in deleted:
        backup_file = os.path.join(BACKUP_DIR, file)
        restore_path = os.path.join(WATCH_FOLDER, file)

        if os.path.exists(backup_file):
            shutil.copy2(backup_file, restore_path)
            print(f"{file} restored!")

    previous_files = current_files
    time.sleep(3)
