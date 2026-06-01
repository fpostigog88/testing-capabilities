#!/usr/bin/env python3
"""URL Shortener — Flask app with SQLite storage."""

import sqlite3
import string
import random
from flask import Flask, request, redirect, jsonify, render_template_string

app = Flask(__name__)
DB_PATH = "urls.db"
BASE62 = string.ascii_letters + string.digits


def init_db() -> None:
    """Create the SQLite database and urls table."""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS urls (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                short_code TEXT UNIQUE NOT NULL,
                long_url TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def encode_id(n: int) -> str:
    """Encode an integer into a base62 short code."""
    if n == 0:
        return BASE62[0]
    result = []
    while n > 0:
        result.append(BASE62[n % 62])
        n //= 62
    return "".join(reversed(result))


def generate_short_code() -> str:
    """Generate a unique 6-character short code."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute("INSERT INTO urls (short_code, long_url) VALUES (?, ?)", ("", ""))
        conn.commit()
        short_code = encode_id(cursor.lastrowid)
        conn.execute("DELETE FROM urls WHERE id = ?", (cursor.lastrowid,))
        conn.commit()
    return short_code


@app.route("/", methods=["GET"])
def index():
    """Render the URL shortener form."""
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head><title>URL Shortener</title></head>
    <body>
        <h1>URL Shortener</h1>
        <form method="POST" action="/shorten">
            <input type="url" name="url" placeholder="Enter long URL" required>
            <button type="submit">Shorten</button>
        </form>
    </body>
    </html>
    """)


@app.route("/shorten", methods=["POST"])
def shorten():
    """Create a short URL from a long URL."""
    long_url = request.form.get("url", "")
    if not long_url:
        return jsonify({"error": "URL is required"}), 400
    
    short_code = generate_short_code()
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("INSERT INTO urls (short_code, long_url) VALUES (?, ?)", (short_code, long_url))
        conn.commit()
    
    short_url = request.host_url + short_code
    return jsonify({"short_url": short_url, "long_url": long_url})


@app.route("/<short_code>", methods=["GET"])
def redirect_url(short_code: str):
    """Redirect from a short code to the original URL."""
    with sqlite3.connect(DB_PATH) as conn:
        row = conn.execute("SELECT long_url FROM urls WHERE short_code = ?", (short_code,)).fetchone()
    if not row:
        return jsonify({"error": "Short code not found"}), 404
    return redirect(row[0])


if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5000)
