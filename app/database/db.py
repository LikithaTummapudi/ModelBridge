
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parents[2] / "modelbridge.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS request_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                provider TEXT NOT NULL,
                model TEXT,
                status TEXT NOT NULL,
                latency_ms REAL NOT NULL,
                fallback_used INTEGER NOT NULL,
                error_message TEXT,
                created_at TEXT NOT NULL
            )
        """)

        connection.commit()

    finally:
        connection.close()


def log_request(
    provider,
    model,
    status,
    latency_ms,
    fallback_used,
    error_message=None
):
    connection = get_connection()

    try:
        connection.execute("""
            INSERT INTO request_logs (
                provider,
                model,
                status,
                latency_ms,
                fallback_used,
                error_message,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, datetime('now'))
        """, (
            provider,
            model,
            status,
            latency_ms,
            int(fallback_used),
            error_message
        ))

        connection.commit()

    finally:
        connection.close()


def get_request_stats():
    connection = get_connection()

    try:
        summary = connection.execute("""
            SELECT
                COUNT(*) AS total_requests,
                SUM(CASE WHEN status = 'success' THEN 1 ELSE 0 END)
                    AS successful_requests,
                SUM(CASE WHEN status = 'failure' THEN 1 ELSE 0 END)
                    AS failed_requests,
                SUM(fallback_used) AS fallback_requests,
                AVG(latency_ms) AS average_latency_ms
            FROM request_logs
        """).fetchone()

        provider_stats = connection.execute("""
            SELECT
                provider,
                COUNT(*) AS total_requests,
                AVG(latency_ms) AS average_latency_ms
            FROM request_logs
            GROUP BY provider
        """).fetchall()

        return {
            "summary": dict(summary),
            "providers": [
                dict(row) for row in provider_stats
            ]
        }

    finally:
        connection.close()
