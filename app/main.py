from fastapi import FastAPI, HTTPException

from app.providers.router import generate_with_fallback

from app.schemas import GenerateRequest, GenerateResponse

from app.providers.registry import get_provider

from app.providers.base import (
    ProviderError,
    ProviderConfigurationError,
    ProviderTimeoutError,
)

import time

from fastapi import HTTPException
from app.database.db import log_request
from app.providers.router import generate_with_fallback

from app.database.db import get_request_stats

from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.database.db import initialize_database


@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield

#application instance created
app = FastAPI(
    title="ModelBridge",
    description="A unified gateway for multiple LLM providers",
    version="1.0.0",
    lifespan=lifespan,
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

@app.get("/stats")
def stats():
    return get_request_stats()

# Generate endpoint
@app.post("/generate",response_model=GenerateResponse)
async def generate(request: GenerateRequest):

    start_time = time.perf_counter()

    try:
        result = await generate_with_fallback(
            request.prompt,
            request.provider
        )

        latency_ms = (time.perf_counter() - start_time) * 1000

        log_request(
            provider=result["provider"],
            model=result["model"],
            status="success",
            latency_ms=latency_ms,
            fallback_used=result["fallback_used"]
        )

        return GenerateResponse(
            provider=result["provider"],
            model=result["model"],
            output=result["output"],
            status="success"
        )

    except ProviderError as error:

        latency_ms = (time.perf_counter() - start_time) * 1000

        log_request(
            provider=request.provider,
            model=None,
            status="failure",
            latency_ms=latency_ms,
            fallback_used=False,
            error_message=str(error)
        )

        raise HTTPException(
            status_code=502,
            detail=str(error)
        )

    try:

        result = await generate_with_fallback(
            prompt=request.prompt,
            primary_provider=request.provider,
        )

        return GenerateResponse(
            status="success",
            provider=result["provider"],
            model=result["model"],
            output=result["output"],
        )

    except ProviderConfigurationError as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    except ProviderAuthenticationError as error:

        raise HTTPException(
            status_code=502,
            detail=str(error)
        )

    except ProviderRequestError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except ProviderTimeoutError as error:

        raise HTTPException(
            status_code=504,
            detail=str(error)
        )

    except ProviderConnectionError as error:

        raise HTTPException(
            status_code=502,
            detail=str(error)
        )

    except ProviderError as error:

        raise HTTPException(
            status_code=502,
            detail=str(error)
        )

    