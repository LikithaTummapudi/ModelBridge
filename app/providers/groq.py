import httpx

from app.config import GROQ_API_KEY, GROQ_MODEL

from app.providers.base import (
    LLMProvider,
    ProviderError,
    ProviderConfigurationError,
    ProviderTimeoutError,
    ProviderConnectionError,
    ProviderAuthenticationError,
    ProviderRequestError,
    ProviderRateLimitError,
    ProviderUnavailableError,
)


class GroqProvider(LLMProvider):

    def __init__(self):
        self.api_key = GROQ_API_KEY
        self.model = GROQ_MODEL

        self.url = (
            "https://api.groq.com/openai/v1/chat/completions"
        )

    async def generate(self, prompt: str) -> str:

        # Check configuration
        if not self.api_key:
            raise ProviderConfigurationError(
                "Groq API key is missing."
            )

        if not self.model:
            raise ProviderConfigurationError(
                "Groq model is not configured."
            )

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        }

        try:
            async with httpx.AsyncClient(
                timeout=30.0
            ) as client:

                response = await client.post(
                    self.url,
                    headers=headers,
                    json=payload,
                )

                response.raise_for_status()

                data = response.json()

                generated_text = (
                    data["choices"][0]["message"]["content"]
                )

                if not generated_text:
                    raise ProviderError(
                        "Groq returned an empty response."
                    )

                return generated_text

        
        except httpx.TimeoutException as error:
            raise ProviderTimeoutError(
                "Groq request timed out."
            ) from error

        except httpx.HTTPStatusError as error:

            status_code = error.response.status_code

            if status_code == 401:
                raise ProviderAuthenticationError(
                    "Groq authentication failed."
                ) from error

            if status_code == 400:
                raise ProviderRequestError(
                    "Groq rejected the request."
                ) from error

            if status_code == 429:

                retry_after = error.response.headers.get(
                    "Retry-After"
                )

                try:
                    retry_after = (
                        float(retry_after)
                        if retry_after is not None
                        else None
                    )
                except ValueError:
                    retry_after = None

                raise ProviderRateLimitError(
                    "Groq rate limit exceeded.",
                    retry_after=retry_after,
                ) from error

            if status_code in (500, 502, 503, 504):
                raise ProviderUnavailableError(
                    f"Groq is temporarily unavailable: "
                    f"HTTP {status_code}."
                ) from error

            raise ProviderError(
                f"Groq API returned HTTP {status_code}."
            ) from error

        except httpx.RequestError as error:
            raise ProviderConnectionError(
                "Could not connect to Groq."
            ) from error

        except (
            KeyError,
            IndexError,
            TypeError,
            ValueError,
        ) as error:
            raise ProviderError(
                "Groq returned an unexpected response."
            ) from error
