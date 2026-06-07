from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("portfolio.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS projects(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        description TEXT
    )
    """)

    cursor.execute("SELECT COUNT(*) FROM projects")
    count = cursor.fetchone()[0]

    if count == 0:
        projects = [
            ("AI Chatbot", "Simple chatbot using Python and Flask"),
            ("Movie Recommendation System", "AI recommendation project"),
            ("AI Tic Tac Toe", "Unbeatable AI game using Minimax")
        ]

        cursor.executemany(
            "INSERT INTO projects(title, description) VALUES (?, ?)",
            projects
        )

    conn.commit()
    conn.close()

@app.route("/")
def home():
    conn = sqlite3.connect("portfolio.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM projects")
    projects = cursor.fetchall()

    conn.close()

    return render_template("index.html", projects=projects)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)