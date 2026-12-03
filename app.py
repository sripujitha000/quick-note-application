
from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "notes.db"


# Create database and table
def create_database():
    conn = sqlite3.connect(DATABASE)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Display application
@app.route("/")
def home():
    return render_template("index.html")


# Save a new note
@app.route("/api/notes", methods=["POST"])
def save_note():
    data = request.get_json()

    content = data.get("content", "").strip()

    if not content:
        return jsonify({"error": "Note cannot be empty"}), 400

    conn = sqlite3.connect(DATABASE)

    conn.execute(
        "INSERT INTO notes (content) VALUES (?)",
        (content,)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Note saved successfully!"
    }), 201


# Get all saved notes
@app.route("/api/notes", methods=["GET"])
def get_notes():
    conn = sqlite3.connect(DATABASE)

    cursor = conn.execute(
        "SELECT id, content FROM notes ORDER BY id DESC"
    )

    notes = [
        {"id": row[0], "content": row[1]}
        for row in cursor.fetchall()
    ]

    conn.close()

    return jsonify(notes)


if __name__ == "__main__":
    create_database()
    app.run(debug=True)
