import httpx
from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_fixed


class HTTPClient:
    def __init__(self) -> None:
        self._client = httpx.AsyncClient(timeout=8.0)

    async def close(self) -> None:
        await self._client.aclose()

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_fixed(0.5),
        retry=retry_if_exception_type((httpx.TimeoutException, httpx.TransportError)),
        reraise=True,
    )
    async def post(self, url: str, payload: dict) -> dict:
        response = await self._client.post(url, json=payload)
        response.raise_for_status()
        return response.json()


http_client = HTTPClient()
