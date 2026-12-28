import time

import httpx
from pydantic import BaseModel

from searchbench.models import Result, VendorResponse
from searchbench.vendors.base import normalize_content

SEARCH_URL = "https://api.search.tinyfish.ai"
# Per-search list price from tinyfish.ai/pricing (docs/vendors.md).
COST_PER_SEARCH_USD = 0.005


class _TinyFishResult(BaseModel):
    url: str
    title: str
    snippet: str | None = None


class _TinyFishResponse(BaseModel):
    results: list[_TinyFishResult]


class TinyFishVendor:
    name = "tinyfish"

    def __init__(self, client: httpx.AsyncClient, api_key: str, max_chars: int) -> None:
        self._client = client
        self._api_key = api_key
        self._max_chars = max_chars

    async def search(self, query: str, k: int) -> VendorResponse:
        start = time.perf_counter()
        # No result-count parameter: one page holds up to 10, cut to k below.
        response = await self._client.get(
            SEARCH_URL,
            headers={"X-API-Key": self._api_key},
            params={"query": query},
        )
        latency_ms = (time.perf_counter() - start) * 1000
        response.raise_for_status()
        raw = response.json()
        parsed = _TinyFishResponse.model_validate(raw)
        results = [
            Result(
                url=r.url,
                title=r.title,
                content=normalize_content(r.snippet or "", self._max_chars),
            )
            for r in parsed.results[:k]
        ]
        return VendorResponse(
            results=results, latency_ms=latency_ms, cost_usd=COST_PER_SEARCH_USD, raw=raw
        )
