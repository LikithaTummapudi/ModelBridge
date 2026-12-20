# Day 8 — Automatic Fallback Routing

## Objective

Implement automatic fallback routing between Gemini and Groq.

When the primary provider encounters an eligible failure, ModelBridge attempts the alternative provider.

## 1. Fallback routing

Fallback routing switches to another provider when the preferred provider cannot successfully process a request.

Example:

```text
Client
  |
  v
Gemini
  |
  X Failure
  |
  v
Groq
  |
  v
Response
```

## 2. Custom provider exceptions

Updated `app/providers/base.py` with:

- ProviderError
- ProviderConfigurationError
- ProviderTimeoutError
- ProviderConnectionError
- ProviderAuthenticationError
- ProviderRequestError

These allow ModelBridge to distinguish different failure categories.

## 3. Error classification

| Error | Fallback behaviour |
|---|---|
| Timeout | Eligible |
| Connection failure | Eligible |
| HTTP 503 | Eligible |
| HTTP 429 | Eligible, subject to limits |
| HTTP 401 | Not eligible |
| HTTP 400 | Not eligible |
| Missing configuration | Not eligible |

The current MVP treats other generic ProviderError failures as eligible. More precise HTTP classification will be added later.

## 4. Provider error handling

Updated both:

- `app/providers/gemini.py`
- `app/providers/groq.py`

Both providers now translate HTTPX errors into consistent custom exceptions.

## 5. Fallback router

Created `app/providers/router.py`.

The `generate_with_fallback()` function:

1. Retrieves the primary provider.
2. Identifies the alternative provider.
3. Attempts the primary provider.
4. Catches eligible failures.
5. Attempts the fallback provider.
6. Returns the successful provider, model and generated output.
7. Raises an error if both providers fail.

## 6. Exception inheritance

Specific exceptions inherit from ProviderError.

Therefore, non-recoverable exceptions must be re-raised before catching the parent ProviderError class.

This ensures that authentication, configuration and invalid-request errors do not accidentally trigger fallback.

## 7. Main application

Updated `app/main.py` to call `generate_with_fallback()` instead of directly selecting and calling a provider.

The API response identifies the provider that actually generated the response.

## 8. Testing

A temporary `test_fallback.py` test simulates a Gemini connection failure by changing its URL to an unavailable local endpoint.

The expected result is that Groq successfully handles the request.

The temporary test file is deleted after verification.

## 9. Key concepts learned

- Automatic fallback
- Provider reliability
- Custom exceptions
- Exception inheritance
- Error classification
- Primary and fallback providers
- Separation of routing and provider logic

## 10. Implementation checklist

- [ ] Updated provider exceptions
- [ ] Updated Gemini and Groq error handling
- [ ] Created fallback router
- [ ] Updated main.py
- [ ] Tested primary success
- [ ] Tested fallback success
- [ ] Tested non-recoverable failures
- [ ] Tested both-provider failure

