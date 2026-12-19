from pydantic import BaseModel, Field


# Request model
class GenerateRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=10000)


# Response model
class GenerateResponse(BaseModel):
    status: str
    provider: str
    model: str
    output: str
