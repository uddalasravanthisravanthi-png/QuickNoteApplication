from flask import Flask, request, jsonify, render_template
import sqlite3
from datetime import datetime, timezone

app = Flask(__name__)

# Connect to SQLite database
def get_db():
    connection = sqlite3.connect("notes.db")
    connection.row_factory = sqlite3.Row
    return connection

# Create database table
def initialize_database():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

# Home page
@app.route("/")
def home():
    return render_template("index.html")

# Save note API
@app.route("/notes", methods=["POST"])
def create_note():

    data = request.get_json(silent=True) or {}
    note = data.get("text", "")

    # Server-side validation
    if not isinstance(note, str) or not note.strip():
        return jsonify({
            "error": "Note cannot be empty"
        }), 400

    created_at = datetime.now(timezone.utc).isoformat()

    with get_db() as conn:
        cursor = conn.execute(
            "INSERT INTO notes (text, created_at) VALUES (?, ?)",
            (note.strip(), created_at)
        )

    return jsonify({
        "id": cursor.lastrowid,
        "text": note.strip(),
        "created_at": created_at
    }), 201

# Get all notes API
@app.route("/notes", methods=["GET"])
def get_notes():

    with get_db() as conn:
        notes = conn.execute(
            "SELECT * FROM notes ORDER BY id DESC"
        ).fetchall()

    return jsonify([dict(note) for note in notes])

if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)