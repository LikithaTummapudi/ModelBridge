import pytest

from app.providers.router import generate_with_retry
from app.providers.base import (
    LLMProvider,
    ProviderUnavailableError
)
from app.providers import router

class FakeProvider(LLMProvider):

    def __init__(self, failures_before_success=0):
        self.failures_before_success = failures_before_success
        self.calls = 0
        self.model = "fake-model"

    async def generate(self, prompt: str) -> str:
        self.calls += 1

        if self.calls <= self.failures_before_success:
            raise ProviderUnavailableError(
                "Simulated provider failure"
            )

        return "Fake response"

@pytest.mark.asyncio
async def test_retry_success():

    provider = FakeProvider(
        failures_before_success=2
    )

    result = await generate_with_retry(
        provider,
        "Explain API gateways.",
        base_delay=0,
        max_delay=0
    )

    assert result == "Fake response"
    assert provider.calls == 3

@pytest.mark.asyncio
async def test_retry_max_attempts():

    provider = FakeProvider(
        failures_before_success=10
    )

    with pytest.raises(ProviderUnavailableError):

        await generate_with_retry(
            provider,
            "Explain API gateways.",
            max_attempts=3,
            base_delay=0,
            max_delay=0
        )

    assert provider.calls == 3

@pytest.mark.asyncio
async def test_retry_max_attempts():

    provider = FakeProvider(
        failures_before_success=10
    )

    with pytest.raises(ProviderUnavailableError):

        await generate_with_retry(
            provider,
            "Explain API gateways.",
            max_attempts=3,
            base_delay=0,
            max_delay=0
        )

    assert provider.calls == 3

class AlwaysFailProvider(LLMProvider):

    def __init__(self):
        self.calls = 0
        self.model = "failing-model"

    async def generate(self, prompt: str) -> str:
        self.calls += 1
        raise ProviderUnavailableError(
            "Provider unavailable"
        )


class SuccessfulProvider(LLMProvider):

    def __init__(self):
        self.calls = 0
        self.model = "working-model"

    async def generate(self, prompt: str) -> str:
        self.calls += 1
        return "Response from fallback"

@pytest.mark.asyncio
async def test_fallback_success(monkeypatch):

    gemini = AlwaysFailProvider()
    groq = SuccessfulProvider()

    def fake_get_provider(name):

        if name == "gemini":
            return gemini

        if name == "groq":
            return groq

        raise ValueError("Unknown provider")

    monkeypatch.setattr(
        router,
        "get_provider",
        fake_get_provider
    )

    result = await router.generate_with_fallback(
        "Explain API gateways.",
        "gemini"
    )

    assert result["provider"] == "groq"
    assert result["output"] == "Response from fallback"
    assert result["fallback_used"] is True

    assert gemini.calls == 3
    assert groq.calls == 1