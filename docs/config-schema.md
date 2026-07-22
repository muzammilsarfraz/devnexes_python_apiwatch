# Endpoint Configuration Schema

Each monitored API is defined using the following fields:

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| name | string | Yes | Display name of the API |
| url | string | Yes | API endpoint URL |
| method | string | Yes | HTTP method (GET by default) |
| expected_status | integer | Yes | Expected HTTP status code |
| timeout | integer | Yes | Maximum wait time (seconds) |
| latency_threshold | integer | Yes | Maximum acceptable response time (ms) |
| retries | integer | Yes | Number of retry attempts |
| validate_json | boolean | No | Whether JSON validation is required |
| required_fields | list | No | Required JSON fields |

Example:

```yaml
apis:
  - name: GitHub API
    url: https://api.github.com
    method: GET
    expected_status: 200
    timeout: 5
    latency_threshold: 1000
    retries: 2
    validate_json: false
```