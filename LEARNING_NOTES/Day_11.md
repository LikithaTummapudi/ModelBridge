# Day 11 — Automated Testing with Pytest

## Objective
Introduce automated testing to ModelBridge using Pytest. Verify schema validation, retry behaviour, fallback routing, database operations and FastAPI endpoints.

## 1. Software Testing
Software testing verifies that an application behaves as expected.

Types:
- Unit testing: Tests individual functions or components.
- Integration testing: Tests multiple components working together.
- API testing: Tests HTTP endpoints.
- End-to-end testing: Tests a complete application workflow.

## 2. Pytest
Pytest is a Python testing framework.

Installation:

```bash
pip install pytest httpx pytest-asyncio
```

Test discovery conventions:
- Test files begin with `test_`.
- Test functions begin with `test_`.

Run tests:

```bash
pytest
pytest -v
```

## 3. Assertions and Exceptions

`assert` verifies expected conditions.

```python
assert result == "Expected output"
```

`pytest.raises()` verifies that an operation raises an expected exception.

```python
with pytest.raises(ValidationError):
    GenerateRequest(prompt="")
```

## 4. Async Testing

Use `pytest.mark.asyncio` to test asynchronous functions.

```python
@pytest.mark.asyncio
async def test_example():
    result = await some_async_function()
    assert result is not None
```

## 5. Mocking

Mocking replaces real dependencies with controlled substitutes during testing.

Benefits:
- Avoids unnecessary API calls.
- Removes dependence on internet connectivity.
- Prevents API quota consumption.
- Makes tests predictable.
- Improves test speed.

Used fake provider classes to simulate success and failure.

## 6. Retry Testing

Tested:
- Successful response after temporary failures.
- Maximum retry attempts.
- Expected provider exceptions.

Verified that a provider configured to fail twice succeeds on its third attempt.

## 7. Fallback Testing

Used `monkeypatch` to replace the actual provider lookup function.

Verified:
- Primary provider is attempted first.
- Primary provider failures trigger retries.
- Fallback provider is called after primary retries are exhausted.
- Fallback response is returned.
- `fallback_used` is set to True.

## 8. Fixtures

A Pytest fixture provides reusable setup and resources.

Used:
- `@pytest.fixture`
- `tmp_path`
- `monkeypatch`

Created temporary SQLite databases to prevent tests from modifying the development database.

## 9. Database Testing

Verified:
- Request insertion.
- Provider and status values.
- Latency values.
- Fallback tracking.
- Request statistics.

## 10. FastAPI Testing

Used `TestClient` to test API endpoints without manually starting a separate server.

Tested:
- Root endpoint.
- Statistics endpoint.
- Generate endpoint with a mocked router.

## 11. Important Concepts

- Unit testing
- Integration testing
- Mocking
- Fixtures
- Assertions
- Exception testing
- Async testing
- Test isolation
- Dependency replacement

## Day 11 Outcome

ModelBridge now has an automated testing foundation.

Its important components can be tested without depending on live Gemini or Groq API calls.

The test suite helps detect regressions and makes future changes safer.