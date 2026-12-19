from fastapi import FastAPI, HTTPException

from app.schemas import GenerateRequest, GenerateResponse

from app.providers.gemini import GeminiProvider

from app.providers.base import (
    ProviderError,
    ProviderConfigurationError,
    ProviderTimeoutError
)

app = FastAPI(title="ModelBridge") #application instance created

gemini_provider = GeminiProvider()

# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to ModelBridge!"   #fastAPI automatically converts the dictionary to JSON response.
    }


# Health endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "ModelBridge"
    }


# Generate endpoint
@app.post("/generate", response_model=GenerateResponse)
async def generate(request: GenerateRequest):

    try:
        output = await gemini_provider.generate(request.prompt)

        return {
            "status": "success",
            "provider": "gemini",
            "model": gemini_provider.model,
            "output": output
        }

    except ProviderConfigurationError as exc:
        raise HTTPException(
            status_code=500,
            detail=str(exc)
        )

    except ProviderTimeoutError as exc:
        raise HTTPException(
            status_code=504,
            detail=str(exc)
        )

    except ProviderError:
        raise HTTPException(
            status_code=502,
            detail="LLM provider failed to generate a response."
        )