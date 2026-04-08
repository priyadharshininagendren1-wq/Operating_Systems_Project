import os
import shutil
import time

WATCH_FOLDER = os.getcwd()
BACKUP_DIR = os.path.expanduser("~/secure_backup")

os.makedirs(BACKUP_DIR, exist_ok=True)

print("Auto Backup Running...")

while True:
    for file in os.listdir(WATCH_FOLDER):
        if file.endswith((".txt", ".docx", ".pptx")):
            source = os.path.join(WATCH_FOLDER, file)
            backup = os.path.join(BACKUP_DIR, file)

            if os.path.exists(source):
                shutil.copy2(source, backup)

    time.sleep(5)
