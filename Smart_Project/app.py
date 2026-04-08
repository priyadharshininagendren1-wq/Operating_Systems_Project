from flask import Flask, render_template
import os

app = Flask(__name__)

BACKUP_DIR = os.path.expanduser("~/secure_backup")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/files")
def files():
    files = os.listdir(BACKUP_DIR)
    return render_template("files.html", files=files)

if __name__ == "__main__":
    app.run(debug=True)
