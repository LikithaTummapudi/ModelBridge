# Day 10 — SQLite Logging & Request Analytics

## Objective
Integrate SQLite into ModelBridge to persist request logs, measure latency, track fallback usage and expose basic analytics.

## 1. SQLite
- SQLite is a lightweight relational database.
- It stores data in a local database file.
- Python provides SQLite support through its built-in `sqlite3` module.
- No separate database server is required.

## 2. SQL Commands
- `CREATE TABLE`: Creates a database table.
- `INSERT`: Adds records.
- `SELECT`: Retrieves records.
- `COUNT()`: Counts records.
- `AVG()`: Calculates averages.
- `GROUP BY`: Groups records for aggregate calculations.

## 3. Request Logging
Created `modelbridge.db` and a `request_logs` table.

Columns:
- `id`: Unique request identifier.
- `provider`: Provider that handled the request.
- `model`: Model used.
- `status`: Success or failure.
- `latency_ms`: Total request latency.
- `fallback_used`: Whether fallback was used.
- `error_message`: Error details.
- `created_at`: Request timestamp.

## 4. Python SQLite Integration
Used:
- `sqlite3.connect()` to establish a database connection.
- `connection.execute()` to execute SQL.
- `connection.commit()` to persist changes.
- `connection.close()` to close connections.
- `sqlite3.Row` to access query results using column names.

Parameterized queries with `?` placeholders help prevent SQL injection.

## 5. Latency Tracking
Used `time.perf_counter()` to measure elapsed time.

```python
start_time = time.perf_counter()

# Perform request

latency_ms = (time.perf_counter() - start_time) * 1000
```

Latency is measured in milliseconds and includes retries and fallback attempts.

## 6. Fallback Tracking
The provider router returns:

- `fallback_used = False` when the primary provider succeeds.
- `fallback_used = True` when the fallback provider succeeds.

This helps analyze provider reliability and fallback frequency.

## 7. Analytics Endpoint
Created `GET /stats`.

It provides:
- Total requests.
- Successful requests.
- Failed requests.
- Fallback requests.
- Average latency.
- Provider-wise request counts and average latency.

## 8. Engineering Considerations
- SQLite operations are synchronous.
- Synchronous database operations can block an async event loop.
- Production systems may use an asynchronous database library or thread pool.
- API keys and sensitive prompts should not be stored in logs.
- Retries and fallback increase total request latency.
- Failure logging should preserve the existing HTTP status-code mappings.

## Day 10 Outcome
ModelBridge now has persistent request logging, latency measurement, fallback tracking and a basic analytics endpoint.

The gateway can now provide insight into its own request performance rather than simply generating responses.