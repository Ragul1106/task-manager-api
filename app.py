from flask import Flask, jsonify, request, render_template
import sqlite3
import os

app = Flask(__name__)

DB_FILE = "tasks.db"

def init_db():
    """Create tasks table if not exists"""
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL
            )
        """)
        conn.commit()

def get_tasks():
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, title FROM tasks")
        rows = cursor.fetchall()
        return [{"id": r[0], "title": r[1]} for r in rows]

def add_task(title):
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
        conn.commit()
        return cursor.lastrowid

def delete_task(task_id):
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id=?", (task_id,))
        conn.commit()

@app.route("/")
def index():
    tasks = get_tasks()
    return render_template("index.html", tasks=tasks)

@app.route("/api/tasks", methods=["GET"])
def api_get_tasks():
    return jsonify(get_tasks())

@app.route("/api/tasks", methods=["POST"])
def api_add_task():
    data = request.get_json()
    title = data.get("title", "").strip()
    if not title:
        return jsonify({"error": "Task title is required"}), 400
    task_id = add_task(title)
    return jsonify({"id": task_id, "title": title})

@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def api_delete_task(task_id):
    delete_task(task_id)
    return jsonify({"message": "Task deleted"})

if __name__ == "__main__":
    if not os.path.exists(DB_FILE):
        init_db()
    app.run(debug=True)
