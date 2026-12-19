# Day 7 — Provider Selection and Routing

## Objective

Implement explicit provider selection so that clients can choose Gemini or Groq through the same ModelBridge endpoint.

## 1. Provider routing

Provider routing determines which LLM provider should handle an incoming request.

Example:

```json
{
  "prompt": "Explain operating systems.",
  "provider": "groq"
}
```

ModelBridge validates the request, selects Groq, invokes its generate method, and returns the response.

## 2. Literal type in Pydantic

Used:

```python
provider: Literal["gemini", "groq"] = "gemini"
```

This restricts accepted provider names to Gemini and Groq.

Gemini is the default if the client does not specify a provider.

## 3. Provider registry

Created `app/providers/registry.py`.

The registry stores provider instances in a dictionary:

```python
providers = {
    "gemini": GeminiProvider(),
    "groq": GroqProvider(),
}
```

The `get_provider()` function retrieves the appropriate provider instance using its name.

## 4. Main application changes

Updated `app/main.py` to:

1. Receive the provider name.
2. Retrieve the provider from the registry.
3. Call its common `generate()` method.
4. Return the generated response and provider information.
5. Handle configuration, timeout, and provider errors.

## 5. Request validation

| Input | Expected result |
|---|---|
| provider = gemini | Accepted |
| provider = groq | Accepted |
| provider = openai | HTTP 422 |
| Missing provider | Defaults to Gemini |
| Empty prompt | HTTP 422 |

Pydantic validates invalid Literal values before the endpoint executes.

## 6. Architecture

```text
Client
  |
FastAPI /generate
  |
Provider Registry
  |
  |-- GeminiProvider
  |
  |-- GroqProvider
```

## 7. Important concepts

- Provider routing
- Provider registry
- Python dictionaries
- Literal types
- Pydantic validation
- Abstraction
- Polymorphism
- Separation of responsibilities

## 8. Implementation checklist

- [ ] Updated GenerateRequest
- [ ] Created provider registry
- [ ] Registered both providers
- [ ] Updated main.py
- [ ] Tested Gemini selection
- [ ] Tested Groq selection
- [ ] Tested default selection
- [ ] Tested invalid inputs

