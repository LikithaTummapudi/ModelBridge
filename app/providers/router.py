
import asyncio

from app.providers.registry import get_provider

from app.providers.base import (
    ProviderError,
    ProviderTimeoutError,
    ProviderConnectionError,
    ProviderRateLimitError,
    ProviderUnavailableError,
)


# Failures that can be retried or trigger fallback.
TRANSIENT_ERRORS = (
    ProviderTimeoutError,
    ProviderConnectionError,
    ProviderRateLimitError,
    ProviderUnavailableError,
)


async def generate_with_retry(
    provider,
    prompt: str,
    max_attempts: int = 3,
    base_delay: float = 1,
    max_delay: float = 4,
    max_retry_after: float = 10,
):

    for attempt in range(1, max_attempts + 1):

        try:

            return await provider.generate(prompt)

        except TRANSIENT_ERRORS as error:

            # Stop if all attempts are exhausted.
            if attempt == max_attempts:
                raise

            # Respect a numeric Retry-After value.
            if (isinstance(error, ProviderRateLimitError) and error.retry_after is not None):
                if error.retry_after > max_retry_after:
                    raise
                delay = max(0, error.retry_after)
            else:
                delay = min(base_delay * (2 ** (attempt - 1)),max_delay,)
            print(
                f"{provider.__class__.__name__} failed. "
                f"Attempt {attempt}/{max_attempts}."
            )
            print(f"Retrying after {delay} seconds...")

            await asyncio.sleep(delay)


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

        output = await generate_with_retry(
            primary,
            prompt,
        )

        return {
            "provider": primary_provider,
            "model": primary.model,
            "output": output,
            "fallback_used": False
        }

    except TRANSIENT_ERRORS as primary_error:

        print(
            f"Primary provider {primary_provider} "
            f"failed after retries: {primary_error}"
        )

        print(f"Switching to {fallback_name}...")

        try:

            output = await generate_with_retry(
                fallback,
                prompt,
            )

            return {
                "provider": fallback_name,
                "model": fallback.model,
                "output": output,
                "fallback_used": True
            }

        except TRANSIENT_ERRORS as fallback_error:

            raise ProviderError(
                f"Both providers failed. "
                f"Primary: {primary_error}. "
                f"Fallback: {fallback_error}."
            ) from fallback_error
