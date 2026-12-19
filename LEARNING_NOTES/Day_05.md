# Day 5 — Provider Abstraction and Clean Architecture

## 1. Problems with the Previous Architecture
- The main.py file contained API routes, configuration, validation and provider-specific logic.
- Adding more providers would make the application difficult to maintain.
- The API layer was tightly coupled to Gemini.

## 2. Provider Abstraction
- Abstraction hides provider-specific implementation details behind a common interface.
- All LLM providers should expose a common generate(prompt) operation.
- Different providers can implement the same operation differently.

## 3. Abstract Base Classes
- Python provides Abstract Base Classes through the abc module.
- ABC is used as the base class for abstract classes.
- @abstractmethod marks methods that subclasses must implement.
- A concrete subclass must implement all abstract methods before it can be instantiated.

## 4. Polymorphism
- Different provider objects can be accessed through a common interface.
- GeminiProvider and GroqProvider can both implement generate().
- The internal implementations can differ while the calling interface remains consistent.

## 5. New Project Structure

- app/main.py: FastAPI application and endpoints.
- app/schemas.py: Pydantic request and response models.
- app/config.py: Environment configuration.
- app/providers/base.py: Common provider abstraction and custom exceptions.
- app/providers/gemini.py: Gemini-specific implementation.

## 6. Provider Interface
Created LLMProvider using ABC.

Defined the abstract asynchronous method:

async def generate(self, prompt: str) -> str

Every concrete provider must implement this method.

## 7. Custom Exceptions
- ProviderError: General provider failure.
- ProviderConfigurationError: Missing or invalid provider configuration.
- ProviderTimeoutError: Provider request timeout.

Custom exceptions prevent the provider implementation from depending directly on FastAPI's HTTPException.

## 8. Gemini Provider
- Created GeminiProvider by inheriting from LLMProvider.
- Moved Gemini-specific HTTP communication into its own module.
- Implemented the common generate() method.
- Kept API credentials and model configuration separate from provider logic.

## 9. FastAPI Integration
- Updated main.py to use GeminiProvider.
- The endpoint calls gemini_provider.generate().
- Converted provider exceptions into suitable HTTP responses.
- Verified that the existing Gemini integration still works.

## 10. Important Concepts
- Abstraction
- Abstract Base Classes
- Inheritance
- Polymorphism
- Separation of concerns
- Custom exceptions
- Modular project architecture

## 11. Pending Work
- Add Groq as a second provider.
- Implement provider selection.
- Create a provider registry or routing mechanism.
- Implement automatic fallback.
- Add retries and monitoring.