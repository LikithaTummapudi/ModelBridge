import sqlite3
import pytest

from app.database import db


@pytest.fixture
def test_database(monkeypatch, tmp_path):

    database_path = tmp_path / "test_modelbridge.db"

    monkeypatch.setattr(
        db,
        "DATABASE_PATH",
        database_path
    )

    db.initialize_database()

    return database_path

def test_log_request(test_database):

    db.log_request(
        provider="gemini",
        model="test-model",
        status="success",
        latency_ms=1200,
        fallback_used=False
    )

    connection = sqlite3.connect(test_database)
    connection.row_factory = sqlite3.Row

    row = connection.execute(
        "SELECT * FROM request_logs"
    ).fetchone()

    connection.close()

    assert row["provider"] == "gemini"
    assert row["status"] == "success"
    assert row["latency_ms"] == 1200
    assert row["fallback_used"] == 0

def test_request_stats(test_database):

    db.log_request(
        provider="gemini",
        model="test-model",
        status="success",
        latency_ms=1000,
        fallback_used=False
    )

    db.log_request(
        provider="groq",
        model="test-model",
        status="success",
        latency_ms=500,
        fallback_used=True
    )

    stats = db.get_request_stats()

    assert stats["summary"]["total_requests"] == 2
    assert stats["summary"]["successful_requests"] == 2
    assert stats["summary"]["fallback_requests"] == 1