
from abc import ABC, abstractmethod


class LLMProvider(ABC):

    @abstractmethod
    async def generate(self, prompt: str) -> str:
        pass


class ProviderError(Exception):
    pass


class ProviderConfigurationError(ProviderError):
    pass


class ProviderTimeoutError(ProviderError):
    pass


class ProviderConnectionError(ProviderError):
    pass


class ProviderAuthenticationError(ProviderError):
    pass


class ProviderRequestError(ProviderError):
    pass


class ProviderRateLimitError(ProviderError):

    def __init__(self, message, retry_after=None):
        super().__init__(message)
        self.retry_after = retry_after

#Used for temporary server-side failures such as HTTP 500, 502, 503 and 504.
class ProviderUnavailableError(ProviderError):
    pass
