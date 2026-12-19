import os
import httpx

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

load_dotenv() #Reads the .env file and makes its values available as environment variables.

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash")

GEMINI_URL = (
    f"https://generativelanguage.googleapis.com/"
    f"v1beta/models/{GEMINI_MODEL}:generateContent"
)

app = FastAPI(title="ModelBridge") #application instance created


# Request model
class GenerateRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=10000)


# Response model
class GenerateResponse(BaseModel):
    status: str
    provider: str
    model: str
    output: str


# Gemini integration
async def generate_with_gemini(prompt: str):

    if not GEMINI_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="Gemini API key is not configured."
        )

    headers = {
        "x-goog-api-key": GEMINI_API_KEY,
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
        async with httpx.AsyncClient(timeout=30.0) as client:  #This creates an asynchronous HTTP client.

            response = await client.post(
                GEMINI_URL,
                headers=headers, #contains our authentication details.
                json=payload #contains the prompt structure.
            )

            response.raise_for_status()

            data = response.json()

            candidates = data.get("candidates", [])

            if not candidates:
                raise HTTPException(
                    status_code=502,
                    detail="Gemini returned no response candidates."
                )

            parts = candidates[0].get("content", {}).get("parts", [])

            generated_text = "".join(
                part.get("text", "") for part in parts
            ).strip()

            if not generated_text:
                raise HTTPException(
                    status_code=502,
                    detail="Gemini did not return generated text."
                )

            return generated_text

    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail="Gemini request timed out."
        )

    except httpx.HTTPStatusError as exc:
        print("Gemini HTTP error:", exc.response.status_code)

        raise HTTPException(
            status_code=502,
            detail="Gemini provider returned an error."
        )

    except httpx.RequestError:
        raise HTTPException(
            status_code=502,
            detail="Could not connect to Gemini."
        )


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

    output = await generate_with_gemini(request.prompt)

    return {
        "status": "success",
        "provider": "gemini",
        "model": GEMINI_MODEL,
        "output": output
    }
