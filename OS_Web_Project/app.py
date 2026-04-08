from flask import Flask, render_template, request, redirect
import os
import shutil
from datetime import datetime

app = Flask(__name__)

BACKUP_DIR = os.path.expanduser("~/secure_backup")
os.makedirs(BACKUP_DIR, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/delete", methods=["POST"])
def delete():
    file_path = request.form["filepath"]

    if os.path.exists(file_path):
        filename = os.path.basename(file_path)
        backup_path = os.path.join(BACKUP_DIR, f"{datetime.now().timestamp()}_{filename}")

        shutil.move(file_path, backup_path)

    return redirect("/")

@app.route("/view")
def view():
    files = os.listdir(BACKUP_DIR)
    return render_template("view.html", files=files)

@app.route("/restore/<filename>")
def restore(filename):
    backup_path = os.path.join(BACKUP_DIR, filename)
    original_path = os.path.join(os.getcwd(), filename)

    shutil.move(backup_path, original_path)

    return redirect("/view")

if __name__ == "__main__":
    app.run(debug=True)
