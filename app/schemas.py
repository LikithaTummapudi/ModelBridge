from pydantic import BaseModel, Field
from typing import Literal

# Request model
class GenerateRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=10000)
    provider: Literal["gemini", "groq"] = "gemini"


# Response model
class GenerateResponse(BaseModel):
    status: str
    provider: str
    model: str
    output: str
