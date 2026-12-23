import pytest
from pydantic import ValidationError

from app.schemas import GenerateRequest


def test_valid_request():
    request = GenerateRequest(
        prompt="Explain API gateways.",
        provider="gemini"
    )

    assert request.prompt == "Explain API gateways."
    assert request.provider == "gemini"


def test_default_provider():
    request = GenerateRequest(
        prompt="Explain Python."
    )

    assert request.provider == "gemini"


def test_empty_prompt():
    with pytest.raises(ValidationError):
        GenerateRequest(prompt="")


def test_invalid_provider():
    with pytest.raises(ValidationError):
        GenerateRequest(
            prompt="Explain Python.",
            provider="openai"
        )