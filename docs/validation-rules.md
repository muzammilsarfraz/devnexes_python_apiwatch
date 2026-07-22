# Validation Rules

The monitoring engine validates each API using these rules:

1. HTTP status must match the expected status.
2. Response time must not exceed the latency threshold.
3. Request must finish before timeout.
4. JSON response must be valid when enabled.
5. Required JSON fields must exist.
6. Network errors are recorded as failures.
7. Consecutive failures are tracked.