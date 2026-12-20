from app.providers.registry import get_provider

from app.providers.base import (
    ProviderTimeoutError,
    ProviderConnectionError,
    ProviderError,
    ProviderConfigurationError,
    ProviderAuthenticationError,
    ProviderRequestError,
)


async def generate_with_fallback(
    prompt: str,
    primary_provider: str,
):

    primary = get_provider(primary_provider)

    fallback_name = (
        "groq" if primary_provider == "gemini"
        else "gemini"
    )

    fallback = get_provider(fallback_name)

    try:

        output = await primary.generate(prompt)

        return {
            "provider": primary_provider,
            "model": primary.model,
            "output": output,
        }

    # These errors must NOT trigger fallback.
    except (
        ProviderConfigurationError,
        ProviderAuthenticationError,
        ProviderRequestError,
    ):
        raise

    # These failures can trigger fallback.
    except (
        ProviderTimeoutError,
        ProviderConnectionError,
        ProviderError,
    ) as primary_error:

        print(
            f"{primary_provider} failed: {primary_error}"
        )

        print(
            f"Trying fallback provider: {fallback_name}"
        )

        try:

            output = await fallback.generate(prompt)

            return {
                "provider": fallback_name,
                "model": fallback.model,
                "output": output,
            }

        # Preserve non-recoverable errors from fallback too.
        except (
            ProviderConfigurationError,
            ProviderAuthenticationError,
            ProviderRequestError,
        ):
            raise

        except (
            ProviderTimeoutError,
            ProviderConnectionError,
            ProviderError,
        ) as fallback_error:

            raise ProviderError(
                f"Both providers failed. "
                f"Primary: {primary_error}. "
                f"Fallback: {fallback_error}."
            ) from fallback_error