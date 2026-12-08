import hashlib
import sqlite3
import subprocess
from flask import Flask, request

app = Flask(__name__)

# Intentional Vulnerability 1: Hardcoded API Secret (Gitleaks)
STRIPE_LIVE_KEY = "sk_live_51N9zQ8K2mP7vX4wR9tY6bC3nM8jL5hF2dG1sA4qW7eR9tY2uI6oP3aS8dF"

@app.route("/user")
def get_user():
    username = request.args.get("username", "")
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # Intentional Vulnerability 2: SQL Injection (Bandit B608)
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return str(cursor.fetchall())

@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    # Intentional Vulnerability 3: Command Injection (Bandit B602)
    output = subprocess.check_output(f"ping -c 1 {host}", shell=True)
    return output

@app.route("/hash")
def hash_password():
    pw = request.args.get("pw", "password")
    # Intentional Vulnerability 4: Weak Cryptographic Hash (Bandit B324)
    return hashlib.md5(pw.encode()).hexdigest()

if __name__ == "__main__":
    # Intentional Vulnerability 5: Debug Mode & Wildcard Bind (Bandit B201 / B104)
    app.run(host="0.0.0.0", port=5000, debug=True)