# Mock API Scenarios

This document defines the test scenarios used to verify the APIWatch monitoring engine.

## Scenario 1 - Healthy API

Description:
API returns HTTP 200 within the configured latency threshold.

Expected Result:
- Status: Success
- Health: Healthy

---

## Scenario 2 - Slow Response

Description:
API returns HTTP 200 but exceeds the latency threshold.

Expected Result:
- Status: Warning
- Health: Slow

---

## Scenario 3 - HTTP 404

Description:
API returns HTTP 404.

Expected Result:
- Status: Failed
- Error Type: Unexpected Status Code

---

## Scenario 4 - HTTP 500

Description:
API returns HTTP 500.

Expected Result:
- Status: Failed
- Error Type: Server Error

---

## Scenario 5 - Timeout

Description:
API does not respond within the configured timeout.

Expected Result:
- Status: Failed
- Error Type: Timeout

---

## Scenario 6 - Invalid JSON

Description:
API returns HTTP 200 but the response body is not valid JSON.

Expected Result:
- Status: Failed
- Error Type: Invalid JSON

---

## Scenario 7 - Missing Required Fields

Description:
JSON response is valid but required fields are missing.

Expected Result:
- Status: Failed
- Error Type: Validation Error