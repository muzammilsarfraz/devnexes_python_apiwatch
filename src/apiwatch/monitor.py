import asyncio
import time
import httpx


async def check_api(client: httpx.AsyncClient, api: dict) -> dict:
    """
    Perform an asynchronous health check for one API.
    """

    start = time.perf_counter()

    try:
        response = await client.request(
            method=api["method"],
            url=api["url"],
            timeout=api["timeout"],
        )

        elapsed = round((time.perf_counter() - start) * 1000, 2)

        return {
            "name": api["name"],
            "url": api["url"],
            "success": response.status_code == api["expected_status"],
            "status_code": response.status_code,
            "response_time": elapsed,
            "error": None,
        }

    except httpx.TimeoutException:
        return {
            "name": api["name"],
            "url": api["url"],
            "success": False,
            "status_code": None,
            "response_time": None,
            "error": "Request timed out",
        }

    except httpx.RequestError as exc:
        return {
            "name": api["name"],
            "url": api["url"],
            "success": False,
            "status_code": None,
            "response_time": None,
            "error": str(exc),
        }


async def check_all_apis(apis: list[dict]) -> list[dict]:
    """
    Run all API checks concurrently.
    """

    async with httpx.AsyncClient() as client:
        tasks = [check_api(client, api) for api in apis]
        return await asyncio.gather(*tasks)