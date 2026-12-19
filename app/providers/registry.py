from app.providers.gemini import GeminiProvider
from app.providers.groq import GroqProvider


providers = {
    "gemini": GeminiProvider(),
    "groq": GroqProvider(),
}


def get_provider(provider_name: str):

    provider = providers.get(provider_name)

    if provider is None:
        raise ValueError(
            f"Unsupported provider: {provider_name}"
        )

    return provider