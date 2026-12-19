from abc import ABC, abstractmethod

class LLMProvider(ABC):
    @abstractmethod
    async def generate(self,prompt:str)->str:
        pass

class ProviderError(Exception):
    pass

class ProviderConfigurationError(ProviderError):
    pass

class ProviderTimeoutError(ProviderError):
    pass