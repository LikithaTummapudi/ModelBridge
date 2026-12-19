from fastapi import FastAPI, HTTPException

from app.schemas import GenerateRequest, GenerateResponse

from app.providers.registry import get_provider

from app.providers.base import (
    ProviderError,
    ProviderConfigurationError,
    ProviderTimeoutError,
)

#application instance created
app = FastAPI(
    title="ModelBridge",
    description="A unified gateway for multiple LLM providers",
    version="1.0.0",
)         


# Home endpoint
@app.get("/")
async def home():
    return {
        "message": "Welcome to ModelBridge!"   #fastAPI automatically converts the dictionary to JSON response.
    }


# Health endpoint
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "ModelBridge"
    }


# Generate endpoint
@app.post(
    "/generate",
    response_model=GenerateResponse
)
async def generate(request: GenerateRequest):

    try:

        provider = get_provider(request.provider)

        output = await provider.generate(request.prompt)

        return GenerateResponse(
            status="success",
            provider=request.provider,
            model=provider.model,
            output=output,
        )

    except ProviderConfigurationError as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    except ProviderTimeoutError as error:

        raise HTTPException(
            status_code=504,
            detail=str(error)
        )

    except ProviderError as error:

        raise HTTPException(
            status_code=502,
            detail=str(error)
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )