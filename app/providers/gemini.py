import httpx

from app.config import GEMINI_API_KEY, GEMINI_MODEL
from app.providers.base import (
    LLMProvider,
    ProviderError,
    ProviderConfigurationError,
    ProviderTimeoutError,
    ProviderConnectionError,
    ProviderAuthenticationError,
    ProviderRequestError,
)

class GeminiProvider(LLMProvider):

    def __init__(self):
        self.api_key = GEMINI_API_KEY
        self.model = GEMINI_MODEL

        self.url = (
            f"https://generativelanguage.googleapis.com/"
            f"v1beta/models/{self.model}:generateContent"
            if self.model
            else None
        )

    async def generate(self, prompt: str) -> str:

        if not self.api_key or not self.model:
            raise ProviderConfigurationError(
                "Gemini configuration is missing."
            )

        headers = {
            "x-goog-api-key": self.api_key,
            "Content-Type": "application/json"
        }

        payload = {
            "contents": [
                {
                    "parts": [
                        {
                            "text": prompt
                        }
                    ]
                }
            ]
        }

        try:
            async with httpx.AsyncClient(timeout=30.0) as client:

                response = await client.post(
                    self.url,
                    headers=headers,
                    json=payload
                )

                response.raise_for_status()

                data = response.json()

                candidates = data.get("candidates", [])

                if not candidates:
                    raise ProviderError(
                        "Gemini returned no response candidates."
                    )

                parts = candidates[0].get(
                    "content", {}
                ).get("parts", [])

                generated_text = "".join(
                    part.get("text", "") for part in parts
                ).strip()

                if not generated_text:
                    raise ProviderError(
                        "Gemini returned no generated text."
                    )

                return generated_text

        except httpx.TimeoutException as error:
                    raise ProviderTimeoutError(
                    "Gemini request timed out."
            ) from error

        except httpx.HTTPStatusError as error:

            status_code = error.response.status_code

            if status_code == 401:
                raise ProviderAuthenticationError(
                    "Gemini authentication failed."
                ) from error

            if status_code == 400:
                raise ProviderRequestError(
                    "Gemini rejected the request."
                ) from error

            raise ProviderError(
                f"Gemini API returned HTTP {status_code}."
            ) from error

        except httpx.RequestError as error:
            raise ProviderConnectionError(
                "Could not connect to Gemini."
            ) from error

        except (
            KeyError,
            IndexError,
            TypeError,
            ValueError,
        ) as error:
            raise ProviderError(
                "Gemini returned an unexpected response."
            ) from error