import httpx
import pytest
import respx

from src.apiwatch.monitor import check_all_apis


@pytest.mark.asyncio
@respx.mock
async def test_check_all_apis_success():
    respx.get("https://api.github.com").mock(
        return_value=httpx.Response(200)
    )

    apis = [
        {
            "name": "GitHub API",
            "url": "https://api.github.com",
            "method": "GET",
            "expected_status": 200,
            "timeout": 5,
        }
    ]

    results = await check_all_apis(apis)

    assert len(results) == 1
    assert results[0]["success"] is True
    assert results[0]["status_code"] == 200