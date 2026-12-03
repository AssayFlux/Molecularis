"""Credential-injected, bounded Galaxy REST client for Molecularis workflows.

The client submits caller-selected workflows to a separately operated Galaxy server.
It does not trust workflow outputs, reinterpret tool results, or claim scientific
validation. API keys are sent only in the x-api-key header and never returned.
"""
from __future__ import annotations

import hashlib
import http.client
import ipaddress
import json
import os
import re
import socket
import time
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from .governance import DataClassification, EgressPolicy

_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_ID = re.compile(r"^[A-Za-z0-9_.:-]{1,200}$")


def _resolve_public_address(host: str) -> str:
    """Resolve once, reject mixed/private answers, and return a pinned public IP."""
    try:
        records = socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)
    except OSError as exc:
        raise RuntimeError("Galaxy destination DNS resolution failed") from exc
    addresses = sorted({record[4][0] for record in records})
    if not addresses:
        raise RuntimeError("Galaxy destination has no usable DNS address")
    for address in addresses:
        try:
            if not ipaddress.ip_address(address).is_global:
                raise RuntimeError("Galaxy destination resolves to a non-global address")
        except ValueError as exc:
            raise RuntimeError("Galaxy destination DNS returned an invalid address") from exc
    return addresses[0]


class _PinnedHTTPSConnection(http.client.HTTPSConnection):
    """Connect to the validated IP while retaining hostname TLS verification."""

    def __init__(self, host: str, *, pinned_ip: str, **kwargs: Any) -> None:
        self._pinned_ip = pinned_ip
        super().__init__(host, **kwargs)

    def connect(self) -> None:
        if self._tunnel_host:
            raise RuntimeError("proxy tunnels are disabled for governed Galaxy egress")
        raw = socket.create_connection(
            (self._pinned_ip, self.port), self.timeout, self.source_address
        )
        self.sock = self._context.wrap_socket(raw, server_hostname=self.host)


class _PinnedHTTPSHandler(urllib.request.HTTPSHandler):
    """Resolve and pin a public IP for each HTTPS request, with TLS SNI intact."""

    def https_open(self, request: urllib.request.Request):
        host = urllib.parse.urlsplit(request.full_url).hostname
        if not host:
            raise RuntimeError("Galaxy request has no destination hostname")
        pinned_ip = _resolve_public_address(host)
        return self.do_open(
            lambda target, **kwargs: _PinnedHTTPSConnection(
                target, pinned_ip=pinned_ip, **kwargs
            ),
            request, context=self._context, check_hostname=self._check_hostname,
        )


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req: Any, fp: Any, code: int, msg: str,
                         headers: Any, newurl: str) -> None:
        raise urllib.error.HTTPError(req.full_url, code, "Redirects are disabled", headers, fp)


class GalaxyClient:
    """Small synchronous Galaxy client with explicit limits and provenance."""

    def __init__(
        self,
        base_url: str,
        api_key: str,
        *,
        timeout_seconds: float = 30.0,
        max_response_bytes: int = 16 * 1024 * 1024,
        opener: Any | None = None,
        egress_policy: EgressPolicy | None = None,
        data_classification: DataClassification = DataClassification.RESTRICTED,
        egress_purpose: str = "galaxy_workflow",
    ) -> None:
        if not isinstance(base_url, str) or not base_url.strip():
            raise ValueError("base_url must be non-empty")
        parsed = urllib.parse.urlsplit(base_url.strip())
        local_http = parsed.hostname in {"localhost", "127.0.0.1", "::1"}
        if parsed.scheme != "https" and not (parsed.scheme == "http" and local_http):
            raise ValueError("Galaxy base_url must use HTTPS (HTTP is allowed only for loopback tests)")
        if not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment:
            raise ValueError("Galaxy base_url must be an origin/path without credentials, query or fragment")
        if not isinstance(api_key, str) or not api_key.strip() or len(api_key) > 4096:
            raise ValueError("api_key must be non-empty text")
        if isinstance(timeout_seconds, bool) or not isinstance(timeout_seconds, (int, float)) or not 0 < timeout_seconds <= 600:
            raise ValueError("timeout_seconds must be in (0, 600]")
        if isinstance(max_response_bytes, bool) or not isinstance(max_response_bytes, int) or not 1 <= max_response_bytes <= 128 * 1024 * 1024:
            raise ValueError("max_response_bytes must be in [1, 128 MiB]")
        self._base = base_url.strip().rstrip("/")
        self._key = api_key
        self._timeout = float(timeout_seconds)
        if egress_policy is not None and not isinstance(egress_policy, EgressPolicy):
            raise ValueError("egress_policy must be an EgressPolicy")
        if not isinstance(data_classification, DataClassification):
            raise ValueError("data_classification must be a DataClassification")
        if not isinstance(egress_purpose, str) or not egress_purpose or len(egress_purpose) > 256:
            raise ValueError("egress_purpose must be non-empty bounded text")
        self._max_response = max_response_bytes
        self._egress_policy = egress_policy
        self._classification = data_classification
        self._egress_purpose = egress_purpose
        # Do not inherit HTTP(S)_PROXY from the process environment.
        self._opener = opener or urllib.request.build_opener(
            urllib.request.ProxyHandler({}), _PinnedHTTPSHandler(), _NoRedirect()
        )

    def _authorize_egress(self, url: str, payload_bytes: int) -> None:
        if self._egress_policy is None:
            raise RuntimeError("Galaxy outbound access is disabled: an explicit EgressPolicy is required")
        self._egress_policy.authorize(
            url=url, purpose=self._egress_purpose,
            classification=self._classification, payload_bytes=payload_bytes,
        )

    @staticmethod
    def _identifier(value: str, name: str) -> str:
        if not isinstance(value, str) or not _ID.fullmatch(value):
            raise ValueError(f"{name} must be a safe Galaxy identifier")
        return value

    def _request(self, method: str, path: str, payload: bytes | None = None,
                 content_type: str = "application/json") -> Any:
        if not path.startswith("/api/") or "?" in path or "#" in path:
            raise ValueError("Galaxy API path must be a fixed /api/ path without query")
        url = self._base + path
        self._authorize_egress(url, len(payload) if payload is not None else self._max_response)
        request = urllib.request.Request(
            url,
            data=payload,
            headers={"x-api-key": self._key, "Accept": "application/json",
                     "Content-Type": content_type},
            method=method,
        )
        try:
            response = self._opener.open(request, timeout=self._timeout)
            with response:
                raw = response.read(self._max_response + 1)
        except urllib.error.HTTPError as exc:
            # Do not include request headers or the API key in surfaced errors.
            detail = exc.read(min(self._max_response, 4096)).decode("utf-8", "replace")
            raise RuntimeError(f"Galaxy API returned HTTP {exc.code}: {detail[:1000]}") from None
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            raise RuntimeError(f"Galaxy API request failed: {type(exc).__name__}") from None
        if len(raw) > self._max_response:
            raise RuntimeError("Galaxy API response exceeds max_response_bytes")
        if not raw:
            return {}
        try:
            return json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise RuntimeError("Galaxy API returned a non-JSON response") from None

    def create_history(self, name: str) -> dict[str, Any]:
        if not isinstance(name, str) or not name.strip() or len(name) > 200:
            raise ValueError("history name must be 1..200 characters")
        result = self._request("POST", "/api/histories",
                               json.dumps({"name": name.strip()}).encode())
        if not isinstance(result, dict) or not isinstance(result.get("id"), str):
            raise RuntimeError("Galaxy did not return a history id")
        return {"history_id": self._identifier(result["id"], "history_id"),
                "name": result.get("name", name.strip())}

    def upload_file(self, history_id: str, file_path: str | Path, *,
                    file_type: str = "auto", max_file_bytes: int = 128 * 1024**2) -> dict[str, Any]:
        history = self._identifier(history_id, "history_id")
        if not isinstance(file_type, str) or not re.fullmatch(r"[A-Za-z0-9_.+-]{1,40}", file_type):
            raise ValueError("file_type must be a safe Galaxy datatype name")
        unresolved_path = Path(file_path).expanduser()
        if unresolved_path.is_symlink():
            raise ValueError("upload input must be a regular non-symlink file")
        path = unresolved_path.resolve(strict=True)
        if not path.is_file():
            raise ValueError("upload input must be a regular non-symlink file")
        if isinstance(max_file_bytes, bool) or not isinstance(max_file_bytes, int) or not 1 <= max_file_bytes <= 128 * 1024**2:
            raise ValueError("max_file_bytes must be in [1, 128 MiB]")
        size = path.stat().st_size
        if size <= 0 or size > max_file_bytes:
            raise ValueError("upload file size is outside configured bounds")
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            while chunk := stream.read(1024 * 1024):
                digest.update(chunk)
        boundary = "molecularis-" + os.urandom(16).hex()
        filename = path.name.replace('"', "_").replace("\r", "_").replace("\n", "_")
        chunks = [
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"history_id\"\r\n\r\n{history}\r\n".encode(),
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"tool_id\"\r\n\r\nupload1\r\n".encode(),
            f'--{boundary}\r\nContent-Disposition: form-data; name="files_0|type"\r\n\r\nupload_dataset\r\n'.encode(),
            f'--{boundary}\r\nContent-Disposition: form-data; name="files_0|file_type"\r\n\r\n{file_type}\r\n'.encode(),
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"files_0|file_data\"; filename=\"{filename}\"\r\nContent-Type: application/octet-stream\r\n\r\n".encode(),
        ]
        with path.open("rb") as stream:
            file_bytes = stream.read(max_file_bytes + 1)
        if len(file_bytes) != size:
            raise RuntimeError("upload file changed while being read")
        body = b"".join(chunks) + file_bytes + f"\r\n--{boundary}--\r\n".encode()
        result = self._request("POST", "/api/tools", body,
                               f"multipart/form-data; boundary={boundary}")
        datasets = result if isinstance(result, list) else [result]
        if not datasets or not isinstance(datasets[0], dict) or not isinstance(datasets[0].get("id"), str):
            raise RuntimeError("Galaxy upload response did not contain a dataset id")
        dataset_id = self._identifier(datasets[0]["id"], "dataset_id")
        return {"dataset_id": dataset_id, "history_id": history, "filename": path.name,
                "size_bytes": size, "sha256": digest.hexdigest(),
                "galaxy_state": datasets[0].get("state", "unknown")}

    def invoke_workflow(self, workflow_id: str, history_id: str,
                        inputs: dict[str, Any], *,
                        parameters: dict[str, Any] | None = None) -> dict[str, Any]:
        workflow = self._identifier(workflow_id, "workflow_id")
        history = self._identifier(history_id, "history_id")
        if not isinstance(inputs, dict) or not inputs or len(inputs) > 500:
            raise ValueError("inputs must be a non-empty mapping of Galaxy workflow input ids")
        if any(not isinstance(key, str) or not _ID.fullmatch(key) for key in inputs):
            raise ValueError("workflow input keys must be safe identifiers")
        if parameters is not None and not isinstance(parameters, dict):
            raise ValueError("parameters must be an object")
        body = {"history_id": history, "inputs": inputs, "parameters": parameters or {}}
        result = self._request("POST", f"/api/workflows/{urllib.parse.quote(workflow, safe='')}/invocations",
                               json.dumps(body, separators=(",", ":"), allow_nan=False).encode())
        if not isinstance(result, dict) or not isinstance(result.get("id"), str):
            raise RuntimeError("Galaxy did not return an invocation id")
        return {"invocation_id": self._identifier(result["id"], "invocation_id"),
                "workflow_id": workflow, "history_id": history,
                "state": result.get("state", "new")}

    def get_invocation(self, workflow_id: str, invocation_id: str) -> dict[str, Any]:
        workflow = self._identifier(workflow_id, "workflow_id")
        invocation = self._identifier(invocation_id, "invocation_id")
        result = self._request(
            "GET", f"/api/invocations/{urllib.parse.quote(invocation, safe='')}",
        )
        if not isinstance(result, dict):
            raise RuntimeError("Galaxy invocation response must be an object")
        return {"invocation_id": invocation, "workflow_id": workflow,
                "state": result.get("state", "unknown"),
                "outputs": result.get("outputs", {}),
                "output_datasets": result.get("output_datasets", []),
                "provenance": {"server": self._base, "retrieved_via": "Galaxy REST API"}}


    def download_dataset(self, dataset_id: str, destination: str | Path, *,
                         max_download_bytes: int = 512 * 1024**2) -> dict[str, Any]:
        """Download one Galaxy dataset to a new file and return its digest."""
        dataset = self._identifier(dataset_id, "dataset_id")
        if isinstance(max_download_bytes, bool) or not isinstance(max_download_bytes, int) or not 1 <= max_download_bytes <= 2 * 1024**3:
            raise ValueError("max_download_bytes must be in [1, 2 GiB]")
        unresolved = Path(destination).expanduser()
        if unresolved.exists() or unresolved.is_symlink():
            raise ValueError("download destination must not already exist or be a symlink")
        parent = unresolved.parent.resolve(strict=True)
        if not parent.is_dir():
            raise ValueError("download destination parent must be a directory")
        target = parent / unresolved.name
        if target.name in {"", ".", ".."}:
            raise ValueError("download destination must name a file")
        url = self._base + f"/api/datasets/{urllib.parse.quote(dataset, safe='')}/display"
        self._authorize_egress(url, max_download_bytes)
        request = urllib.request.Request(url, headers={"x-api-key": self._key,
                                    "Accept": "application/octet-stream"}, method="GET")
        digest = hashlib.sha256()
        size = 0
        temp_name = None
        target_created = False
        try:
            response = self._opener.open(request, timeout=self._timeout)
            with response:
                fd, temp_name = tempfile.mkstemp(prefix=".molecularis-galaxy-", dir=parent)
                with os.fdopen(fd, "wb") as stream:
                    while True:
                        chunk = response.read(1024 * 1024)
                        if not chunk:
                            break
                        size += len(chunk)
                        if size > max_download_bytes:
                            raise RuntimeError("Galaxy dataset exceeds max_download_bytes")
                        digest.update(chunk)
                        stream.write(chunk)
                    stream.flush()
                    os.fsync(stream.fileno())
            if size == 0:
                raise RuntimeError("Galaxy returned an empty dataset")

            # Prefer atomic no-overwrite publication when hard links are supported.
            link = getattr(os, "link", None)
            if callable(link):
                try:
                    link(temp_name, target)
                except FileExistsError:
                    raise ValueError("download destination must not already exist") from None
                except (NotImplementedError, OSError):
                    # Some platforms (including some Android builds) lack hard-link support.
                    pass
                else:
                    target_created = True
                    os.unlink(temp_name)
                    temp_name = None
                    target_created = False

            # Portable fallback: reserve the name exclusively, then copy the completed
            # temporary file. This prevents overwrites, including a destination created
            # after the initial check. The final path may be visible while this copy runs.
            if temp_name is not None:
                try:
                    target_fd = os.open(
                        target, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600
                    )
                except FileExistsError:
                    raise ValueError("download destination must not already exist") from None
                target_created = True
                with os.fdopen(target_fd, "wb") as output, open(temp_name, "rb") as source:
                    while True:
                        chunk = source.read(1024 * 1024)
                        if not chunk:
                            break
                        output.write(chunk)
                    output.flush()
                    os.fsync(output.fileno())
                os.unlink(temp_name)
                temp_name = None
                target_created = False
        except urllib.error.HTTPError as exc:
            detail = exc.read(4096).decode("utf-8", "replace")
            raise RuntimeError(f"Galaxy dataset download returned HTTP {exc.code}: {detail[:1000]}") from None
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            raise RuntimeError(f"Galaxy dataset download failed: {type(exc).__name__}") from None
        finally:
            if target_created:
                try:
                    os.unlink(target)
                except OSError:
                    pass
            if temp_name is not None:
                try:
                    os.unlink(temp_name)
                except OSError:
                    pass
        return {"dataset_id": dataset, "path": str(target), "size_bytes": size,
                "sha256": digest.hexdigest(), "retrieval_status": "downloaded"}

    def wait_for_invocation(self, workflow_id: str, invocation_id: str, *,
                            timeout_seconds: float = 3600, poll_seconds: float = 5) -> dict[str, Any]:
        if isinstance(timeout_seconds, bool) or not isinstance(timeout_seconds, (int, float)) or not 0 < timeout_seconds <= 86400:
            raise ValueError("timeout_seconds must be in (0, 86400]")
        if isinstance(poll_seconds, bool) or not isinstance(poll_seconds, (int, float)) or not 0.2 <= poll_seconds <= 60:
            raise ValueError("poll_seconds must be in [0.2, 60]")
        deadline = time.monotonic() + timeout_seconds
        while True:
            result = self.get_invocation(workflow_id, invocation_id)
            if result["state"] in {"ok", "error", "failed", "cancelled"}:
                return result
            if time.monotonic() >= deadline:
                return {**result, "state": "timeout", "terminal": False}
            time.sleep(poll_seconds)
