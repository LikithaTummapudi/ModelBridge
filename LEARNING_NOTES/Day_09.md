# Day 9 — Retries, Timeouts and Rate-Limit Handling

## Objective

Improve ModelBridge reliability by introducing bounded retries, exponential backoff, rate-limit handling and better provider error classification.

## 1. Retry vs fallback

**Retry:** Attempt the same provider again after a temporary failure.

**Fallback:** Switch to an alternative provider after the primary provider fails.

Our request strategy is:

1. Attempt the primary provider.
2. Retry it after eligible temporary failures.
3. Switch to the fallback provider if the primary attempts are exhausted.
4. Return an error if both providers fail.

## 2. Exponential backoff

Exponential backoff gradually increases the delay between retry attempts.

Formula:

```text
delay = base_delay * 2^retry_number
```

Our configuration:

- Maximum attempts: 3 total attempts.
- Initial delay: 1 second.
- Maximum delay: 4 seconds.

The actual delays are 1 second and 2 seconds before the final attempt.

## 3. Asynchronous waiting

Used:

```python
await asyncio.sleep(delay)
```

This allows the asynchronous event loop to handle other tasks while a request waits.

`time.sleep()` would block the execution thread.

## 4. New custom exceptions

Added to `app/providers/base.py`:

- ProviderRateLimitError
- ProviderUnavailableError

ProviderRateLimitError stores the optional `retry_after` value.

## 5. Provider error classification

| HTTP status | Classification |
|---|---|
| 400 | ProviderRequestError |
| 401 | ProviderAuthenticationError |
| 429 | ProviderRateLimitError |
| 500 | ProviderUnavailableError |
| 502 | ProviderUnavailableError |
| 503 | ProviderUnavailableError |
| 504 | ProviderUnavailableError |

Timeout and connection failures are also treated as transient failures.

## 6. Retry-After

The providers inspect the numeric-seconds form of the `Retry-After` response header.

If the requested waiting time is within the configured maximum, ModelBridge waits for that period.

If the requested delay is too long, it stops retrying that provider and allows fallback to take over.

HTTP-date form parsing is not implemented yet.

## 7. Router implementation

Updated `app/providers/router.py`.

### generate_with_retry()

- Calls the provider.
- Catches transient errors.
- Waits using exponential backoff.
- Stops after the maximum number of attempts.

### generate_with_fallback()

- Attempts the primary provider with retries.
- Switches to the alternative provider after eligible failures.
- Gives the alternative provider its own retry attempts.
- Returns the response from the provider that succeeds.
- Raises an error if both providers fail.

## 8. Testing

Created a temporary `test_retry.py` using a FakeProvider.

The fake provider simulates temporary failures before succeeding.

This verifies retry behaviour without consuming actual LLM API quota.

## 9. Key concepts learned

- Retry mechanisms
- Automatic fallback
- Exponential backoff
- Bounded retries
- Asynchronous waiting
- Rate limiting
- Retry-After
- Transient vs non-transient failures
- Provider reliability



