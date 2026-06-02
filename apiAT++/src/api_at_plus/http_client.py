import json
import time
from dataclasses import dataclass
from typing import Any
from urllib import error, parse, request


try:
    import httpx
except ImportError:  # pragma: no cover - fallback keeps the framework bootstrap-friendly.
    httpx = None


@dataclass
class ApiResponse:
    status_code: int
    headers: dict
    body: Any
    elapsed_ms: int


class ApiClient:
    def __init__(self, base_url: str, timeout: float = 30.0):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def send(self, method: str, path: str, headers=None, query=None, body=None) -> ApiResponse:
        method = method.upper()
        headers = headers or {}
        query = query or {}
        url = self.base_url + path
        clean_query = {k: v for k, v in query.items() if v is not None and v != ""}
        if clean_query:
            url += "?" + parse.urlencode(clean_query)
        started = time.perf_counter()
        if httpx is not None:
            with httpx.Client(timeout=self.timeout) as client:
                try:
                    resp = client.request(method, url, headers=headers, json=body if method != "GET" else None)
                    elapsed = int((time.perf_counter() - started) * 1000)
                    return ApiResponse(resp.status_code, dict(resp.headers), _parse_body(resp.text), elapsed)
                except httpx.RequestError as exc:
                    elapsed = int((time.perf_counter() - started) * 1000)
                    return ApiResponse(0, {}, {"error": {"code": "connection_error", "message": str(exc)}}, elapsed)
        return self._send_urllib(method, url, headers, body, started)

    def _send_urllib(self, method: str, url: str, headers: dict, body: Any, started: float) -> ApiResponse:
        data = None
        req_headers = dict(headers)
        if method != "GET" and body is not None:
            data = json.dumps(body).encode("utf-8")
            req_headers.setdefault("Content-Type", "application/json")
        req = request.Request(url, data=data, headers=req_headers, method=method)
        try:
            with request.urlopen(req, timeout=self.timeout) as resp:
                text = resp.read().decode("utf-8")
                elapsed = int((time.perf_counter() - started) * 1000)
                return ApiResponse(resp.status, dict(resp.headers), _parse_body(text), elapsed)
        except error.HTTPError as exc:
            text = exc.read().decode("utf-8")
            elapsed = int((time.perf_counter() - started) * 1000)
            return ApiResponse(exc.code, dict(exc.headers), _parse_body(text), elapsed)
        except error.URLError as exc:
            elapsed = int((time.perf_counter() - started) * 1000)
            return ApiResponse(0, {}, {"error": {"code": "connection_error", "message": str(exc)}}, elapsed)


def _parse_body(text: str) -> Any:
    if not text:
        return None
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return text
