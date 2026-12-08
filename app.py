import hashlib
import os
import sqlite3
import subprocess
from flask import Flask, request

app = Flask(__name__)

# Fix 1: Load secret from environment variable instead of hardcoding
STRIPE_LIVE_KEY = os.environ.get("STRIPE_LIVE_KEY", "")

@app.route("/user")
def get_user():
    username = request.args.get("username", "")
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # Fix 2: Parameterized query prevents SQL Injection
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    return str(cursor.fetchall())

@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    # Fix 3: Argument list without shell=True prevents Command Injection
    result = subprocess.run(
        ["/bin/ping", "-c", "1", host],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout

@app.route("/hash")
def hash_password():
    pw = request.args.get("pw", "password")
    # Fix 4: Use SHA-256 instead of weak MD5
    return hashlib.sha256(pw.encode()).hexdigest()

if __name__ == "__main__":
    # Fix 5: Disable debug mode and bind to localhost
    app.run(host="127.0.0.1", port=5000, debug=False)