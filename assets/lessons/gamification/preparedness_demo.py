"""Classroom Flask + SQLite demo with one synthetic household."""
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, jsonify, request, send_from_directory

TASKS = {"water": 10, "contacts": 10, "drill": 10}
DEMO_USER = "demo-household"


def create_app(database):
    app = Flask(__name__)
    with closing(sqlite3.connect(database)) as db, db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS completions (
                user_id TEXT NOT NULL,
                task_id TEXT NOT NULL,
                PRIMARY KEY (user_id, task_id)
            )
        """)

    def progress(db):
        rows = db.execute(
            "SELECT task_id FROM completions WHERE user_id = ? ORDER BY task_id",
            (DEMO_USER,),
        )
        completed = [row[0] for row in rows]
        points = sum(TASKS[task] for task in completed)
        return {
            "completed": completed,
            "points": points,
            "level": 1 + points // 20,
            "badge": "First Steps" if len(completed) >= 2 else None,
            "percent": round(100 * len(completed) / len(TASKS)),
        }

    @app.get("/")
    def index():
        return send_from_directory(Path(__file__).resolve().parent, "preparedness.html")

    @app.get("/api/progress")
    def read_progress():
        with closing(sqlite3.connect(database)) as db, db:
            return jsonify(progress(db))

    @app.put("/api/progress/<task_id>")
    def complete_task(task_id):
        if task_id not in TASKS:
            return jsonify(message="Unknown checklist task."), 400
        with closing(sqlite3.connect(database)) as db, db:
            db.execute("""
                INSERT INTO completions (user_id, task_id) VALUES (?, ?)
                ON CONFLICT(user_id, task_id) DO NOTHING
            """, (DEMO_USER, task_id))
            return jsonify(progress(db))

    return app


if __name__ == "__main__":
    create_app("preparedness-demo.sqlite").run(port=5050)
