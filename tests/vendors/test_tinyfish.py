import httpx
import pytest
import respx
from pydantic import ValidationError

from searchbench.vendors.base import SearchVendor
from searchbench.vendors.tinyfish import COST_PER_SEARCH_USD, SEARCH_URL, TinyFishVendor

PAYLOAD = {
    "query": "postgresql default port",
    "results": [
        {
            "position": 1,
            "site_name": "www.postgresql.org",
            "url": "https://www.postgresql.org/docs/current/runtime-config-connection.html",
            "title": "Connections",
            "snippet": "The TCP port the server   listens on; 5432 by default.",
        },
        {"position": 2, "url": "https://b.example", "title": "B", "snippet": "z" * 50},
        {"position": 3, "url": "https://c.example", "title": "", "snippet": None},
    ],
    "total_results": 3,
    "page": 0,
}


@respx.mock
async def test_search_maps_snippets_and_sends_only_the_query() -> None:
    route = respx.get(SEARCH_URL).mock(return_value=httpx.Response(200, json=PAYLOAD))

    async with httpx.AsyncClient() as client:
        vendor: SearchVendor = TinyFishVendor(client, "tf-key", max_chars=30)
        response = await vendor.search("postgresql default port", k=5)

    request = route.calls.last.request
    assert request.headers["X-API-Key"] == "tf-key"
    assert dict(request.url.params) == {"query": "postgresql default port"}
    assert request.content == b""
    assert response.results[0].content == "The TCP port the server listen"
    assert response.results[1].content == "z" * 30
    assert response.results[2].title == ""
    assert response.results[2].content == ""
    assert response.cost_usd == COST_PER_SEARCH_USD
    assert response.latency_ms >= 0
    assert response.raw == PAYLOAD


@respx.mock
async def test_search_keeps_at_most_k_results() -> None:
    respx.get(SEARCH_URL).mock(return_value=httpx.Response(200, json=PAYLOAD))

    async with httpx.AsyncClient() as client:
        response = await TinyFishVendor(client, "k", max_chars=100).search("q", k=1)

    assert len(response.results) == 1


@respx.mock
async def test_empty_results_list_means_no_results() -> None:
    respx.get(SEARCH_URL).mock(return_value=httpx.Response(200, json={"results": []}))

    async with httpx.AsyncClient() as client:
        response = await TinyFishVendor(client, "k", max_chars=100).search("q", k=5)

    assert response.results == []


@pytest.mark.parametrize("payload", [{"query": "q"}, {"results": None}])
@respx.mock
async def test_missing_or_null_results_list_raises(payload: dict[str, object]) -> None:
    respx.get(SEARCH_URL).mock(return_value=httpx.Response(200, json=payload))

    async with httpx.AsyncClient() as client:
        with pytest.raises(ValidationError):
            await TinyFishVendor(client, "k", max_chars=100).search("q", k=5)


@pytest.mark.parametrize("status", [400, 401, 408, 429, 500])
@respx.mock
async def test_http_errors_propagate_for_the_runner(status: int) -> None:
    respx.get(SEARCH_URL).mock(return_value=httpx.Response(status, json={"error": "e"}))

    async with httpx.AsyncClient() as client:
        with pytest.raises(httpx.HTTPStatusError) as exc:
            await TinyFishVendor(client, "k", max_chars=100).search("q", k=5)

    assert exc.value.response.status_code == status


@respx.mock
async def test_malformed_payload_raises() -> None:
    respx.get(SEARCH_URL).mock(return_value=httpx.Response(200, json={"results": [{"url": 1}]}))

    async with httpx.AsyncClient() as client:
        with pytest.raises(ValidationError):
            await TinyFishVendor(client, "k", max_chars=100).search("q", k=5)
