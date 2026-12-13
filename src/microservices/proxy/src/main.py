import random
from collections.abc import Mapping
from contextlib import asynccontextmanager
from dataclasses import dataclass

import uvicorn
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import Response
from httpx2 import AsyncClient, RequestError, TimeoutException
from httpx2 import Response as httpx_Response

from src.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with AsyncClient() as client:
        app.state.client = client
        yield


app = FastAPI(lifespan=lifespan)


@dataclass
class ProxyRequest:
    method: str
    path: str
    headers: Mapping[str, str]
    query: str
    body: bytes


def get_proxy_link(path: str):
    if path.startswith("/api/movies"):
        use_new = random.randrange(100) < settings.routing.movies_migration_percent
        return settings.routing.movies_service_url if use_new else settings.routing.monolith_url
    if path.startswith("/api/events"):
        return settings.routing.events_service_url
    return settings.routing.monolith_url


async def parse_request(request: Request) -> ProxyRequest:
    body = await request.body()
    return ProxyRequest(
        method=request.method, path=request.url.path, query=request.url.query, headers=request.headers, body=body
    )


async def proxy_request(client: AsyncClient, parsed_request: ProxyRequest, url: str) -> httpx_Response:
    try:
        response = await client.request(
            method=parsed_request.method,
            url=url + parsed_request.path,
            headers=parsed_request.headers,
            params=parsed_request.query,
            content=parsed_request.body or None,
        )
    except TimeoutException:
        raise HTTPException(status_code=504, detail="Upstream timeout")
    except RequestError:
        raise HTTPException(status_code=502, detail="Upstream unavailable")
    return response


@app.get("/health")
async def health() -> dict[str, bool]:
    return {"status": True}


@app.api_route("/api/{path:path}", methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS", "HEAD"])
async def proxy(request: Request):
    client: AsyncClient = request.app.state.client
    parsed_request = await parse_request(request=request)
    url = get_proxy_link(parsed_request.path)
    response = await proxy_request(client, parsed_request, url)
    return Response(status_code=response.status_code, headers=response.headers, content=response.content)


if __name__ == "__main__":
    uvicorn.run("src.main:app", port=settings.routing.port, host="0.0.0.0")
