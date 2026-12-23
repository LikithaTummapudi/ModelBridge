from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_endpoint():

    response = client.get("/")

    assert response.status_code == 200

def test_stats_endpoint():

    response = client.get("/stats")

    assert response.status_code == 200

    data = response.json()

    assert "summary" in data
    assert "providers" in data

import app.main as main_module


def test_generate_endpoint(monkeypatch):

    async def fake_generate(prompt, primary_provider):

        return {
            "provider": "gemini",
            "model": "fake-model",
            "output": "Fake generated response",
            "fallback_used": False
        }

    monkeypatch.setattr(
        main_module,
        "generate_with_fallback",
        fake_generate
    )

    response = client.post(
        "/generate",
        json={
            "prompt": "Explain API gateways.",
            "provider": "gemini"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["provider"] == "gemini"
    assert data["output"] == "Fake generated response"