from __future__ import annotations

import base64
from typing import Any
from urllib.parse import unquote

from mangum.types import Headers, LambdaConfig


def maybe_encode_body(body: str | bytes, *, is_base64: bool) -> bytes:
    pass


def get_server_and_port(headers: dict[str, Any]) -> tuple[str, int]:
    pass


def strip_api_gateway_path(path: str, *, api_gateway_base_path: str) -> str:
    pass


def handle_multi_value_headers(
    response_headers: Headers,
) -> tuple[dict[str, str], dict[str, list[str]]]:
    pass


def handle_base64_response_body(
    body: bytes,
    headers: dict[str, str],
    text_mime_types: list[str],
) -> tuple[str, bool]:
    pass


def handle_exclude_headers(headers: dict[str, Any], config: LambdaConfig) -> dict[str, Any]:
    pass
