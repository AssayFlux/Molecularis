from __future__ import annotations

import io
import json

import pytest

from molecularis.galaxy import GalaxyClient
from molecularis.governance import DataClassification, EgressGrant, EgressPolicy


def policy() -> EgressPolicy:
    return EgressPolicy((EgressGrant(
        "galaxy.example.org", "galaxy_workflow", DataClassification.RESTRICTED,
        512 * 1024 * 1024,
    ),))


class Response:
    def __init__(self, payload: object):
        self.data = json.dumps(payload).encode()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self, size: int = -1) -> bytes:
        return self.data if size < 0 else self.data[:size]


class Opener:
    def __init__(self, *payloads: object):
        self.payloads = list(payloads)
        self.requests = []

    def open(self, request, timeout):
        self.requests.append((request, timeout))
        return Response(self.payloads.pop(0))


def test_galaxy_client_sends_api_key_only_as_header_and_creates_history() -> None:
    opener = Opener({"id": "history-1", "name": "test"})
    client = GalaxyClient("https://galaxy.example.org", "secret-key", opener=opener, egress_policy=policy())
    result = client.create_history("test")
    request, timeout = opener.requests[0]
    assert result == {"history_id": "history-1", "name": "test"}
    assert request.get_header("X-api-key") == "secret-key"
    assert "secret-key" not in request.full_url
    assert timeout == 30.0


def test_galaxy_client_invokes_workflow_and_returns_provenance() -> None:
    opener = Opener({"id": "inv-1", "state": "new"},
                    {"id": "inv-1", "state": "ok", "outputs": {"out": ["dataset-1"]}})
    client = GalaxyClient("https://galaxy.example.org", "key", opener=opener, egress_policy=policy())
    submitted = client.invoke_workflow("workflow-1", "history-1", {"input-1": {"id": "dataset-1"}})
    result = client.get_invocation("workflow-1", submitted["invocation_id"])
    assert submitted["state"] == "new"
    assert result["state"] == "ok"
    assert result["outputs"] == {"out": ["dataset-1"]}
    assert result["provenance"]["retrieved_via"] == "Galaxy REST API"


def test_galaxy_client_rejects_non_tls_remote_server_and_unsafe_ids() -> None:
    with pytest.raises(ValueError, match="HTTPS"):
        GalaxyClient("http://galaxy.example.org", "key")
    client = GalaxyClient("https://galaxy.example.org", "key", opener=Opener(), egress_policy=policy())
    with pytest.raises(ValueError, match="workflow_id"):
        client.invoke_workflow("../other", "history-1", {"input-1": {}})
    with pytest.raises(ValueError, match="inputs"):
        client.invoke_workflow("workflow-1", "history-1", {})


def test_galaxy_client_rejects_redirects_and_oversized_responses() -> None:
    from urllib.error import HTTPError

    class RedirectingOpener:
        def open(self, request, timeout):
            raise HTTPError(request.full_url, 302, "redirect", {}, io.BytesIO(b""))

    client = GalaxyClient("https://galaxy.example.org", "key", opener=RedirectingOpener(), egress_policy=policy())
    with pytest.raises(RuntimeError, match="HTTP 302"):
        client.create_history("test")

    class LargeResponse:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def read(self, size=-1):
            return b"x" * size

    class LargeOpener:
        def open(self, request, timeout):
            return LargeResponse()

    client = GalaxyClient("https://galaxy.example.org", "key",
                          max_response_bytes=10, opener=LargeOpener(), egress_policy=policy())
    with pytest.raises(RuntimeError, match="exceeds"):
        client.create_history("test")


def test_galaxy_upload_records_file_digest_and_dataset_id(tmp_path) -> None:
    source = tmp_path / "reads.fastq"
    source.write_bytes(b"@r1\\nACGT\\n+\\n!!!!\\n")
    opener = Opener([{"id": "dataset-1", "state": "ok"}])
    client = GalaxyClient("https://galaxy.example.org", "key", opener=opener, egress_policy=policy())
    result = client.upload_file("history-1", source, file_type="fastqsanger")
    assert result["dataset_id"] == "dataset-1"
    assert result["size_bytes"] == source.stat().st_size
    assert len(result["sha256"]) == 64
    request, _ = opener.requests[0]
    assert request.get_header("Content-type").startswith("multipart/form-data")
    assert b"reads.fastq" in request.data


def test_galaxy_downloads_output_dataset_with_digest(tmp_path) -> None:
    import hashlib

    class RawResponse:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def read(self, size=-1):
            payload = b"scientific-result"
            if not hasattr(self, "sent"):
                self.sent = True
                return payload
            return b""

    class RawOpener:
        def open(self, request, timeout):
            assert request.full_url.endswith("/api/datasets/dataset-1/display")
            assert request.get_header("X-api-key") == "key"
            return RawResponse()

    destination = tmp_path / "result.tsv"
    client = GalaxyClient("https://galaxy.example.org", "key", opener=RawOpener(), egress_policy=policy())
    result = client.download_dataset("dataset-1", destination)
    assert destination.read_bytes() == b"scientific-result"
    assert result["sha256"] == hashlib.sha256(b"scientific-result").hexdigest()
    assert result["retrieval_status"] == "downloaded"


def test_galaxy_download_fallback_without_hardlink_support(tmp_path, monkeypatch) -> None:
    import molecularis.galaxy as galaxy_module

    monkeypatch.delattr(galaxy_module.os, "link", raising=False)

    class RawResponse:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def read(self, size=-1):
            if not hasattr(self, "sent"):
                self.sent = True
                return b"fallback-result"
            return b""

    class RawOpener:
        def open(self, request, timeout):
            return RawResponse()

    destination = tmp_path / "fallback.tsv"
    client = GalaxyClient("https://galaxy.example.org", "key",
                          opener=RawOpener(), egress_policy=policy())
    result = client.download_dataset("dataset-1", destination)
    assert destination.read_bytes() == b"fallback-result"
    assert result["size_bytes"] == len(b"fallback-result")


def test_galaxy_download_fallback_never_overwrites_racing_destination(tmp_path, monkeypatch) -> None:
    import molecularis.galaxy as galaxy_module

    monkeypatch.delattr(galaxy_module.os, "link", raising=False)
    destination = tmp_path / "raced.tsv"

    class RawResponse:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def read(self, size=-1):
            if not hasattr(self, "sent"):
                self.sent = True
                destination.write_bytes(b"created-by-another-process")
                return b"download-payload"
            return b""

    class RawOpener:
        def open(self, request, timeout):
            return RawResponse()

    client = GalaxyClient("https://galaxy.example.org", "key",
                          opener=RawOpener(), egress_policy=policy())
    with pytest.raises(ValueError, match="must not already exist"):
        client.download_dataset("dataset-1", destination)
    assert destination.read_bytes() == b"created-by-another-process"
    assert not list(tmp_path.glob(".molecularis-galaxy-*"))


def test_galaxy_download_refuses_overwrite_and_bounds_bytes(tmp_path) -> None:
    destination = tmp_path / "existing.bin"
    destination.write_bytes(b"keep")
    client = GalaxyClient("https://galaxy.example.org", "key", opener=Opener())
    with pytest.raises(ValueError, match="must not already exist"):
        client.download_dataset("dataset-1", destination)

    class RawResponse:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def read(self, size=-1):
            return b"0123456789"

    class RawOpener:
        def open(self, request, timeout):
            return RawResponse()

    client = GalaxyClient("https://galaxy.example.org", "key", opener=RawOpener(), egress_policy=policy())
    with pytest.raises(RuntimeError, match="exceeds max_download_bytes"):
        client.download_dataset("dataset-1", tmp_path / "too-large.bin", max_download_bytes=5)


def test_galaxy_client_fails_closed_without_egress_policy() -> None:
    client = GalaxyClient("https://galaxy.example.org", "key", opener=Opener({"id": "h"}))
    with pytest.raises(RuntimeError, match="EgressPolicy is required"):
        client.create_history("blocked")


def test_galaxy_client_denies_unapproved_recipient_before_transport() -> None:
    opener = Opener({"id": "h"})
    denied = EgressPolicy((EgressGrant(
        "other.example.org", "galaxy_workflow", DataClassification.RESTRICTED, 1024,
    ),))
    client = GalaxyClient("https://galaxy.example.org", "key", opener=opener,
                          egress_policy=denied)
    from molecularis.governance import EgressDenied
    with pytest.raises(EgressDenied):
        client.create_history("blocked")
    assert opener.requests == []



def test_galaxy_dns_resolution_rejects_private_or_mixed_answers(monkeypatch):
    import socket
    from molecularis.galaxy import _resolve_public_address

    public = (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("93.184.216.34", 443))
    private = (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("127.0.0.1", 443))
    monkeypatch.setattr(socket, "getaddrinfo", lambda *args, **kwargs: [public])
    assert _resolve_public_address("galaxy.example.org") == "93.184.216.34"
    monkeypatch.setattr(socket, "getaddrinfo", lambda *args, **kwargs: [public, private])
    with pytest.raises(RuntimeError, match="non-global"):
        _resolve_public_address("galaxy.example.org")


def test_pinned_https_connection_uses_validated_ip_and_original_tls_hostname(monkeypatch):
    import socket
    import ssl
    from molecularis.galaxy import _PinnedHTTPSConnection

    observed = {}

    class FakeTLSContext:
        verify_mode = ssl.CERT_REQUIRED
        check_hostname = False

        def wrap_socket(self, raw, server_hostname):
            observed["server_hostname"] = server_hostname
            return raw

    raw_socket = object()
    def fake_create_connection(address, timeout, source_address):
        observed["address"] = address
        return raw_socket

    monkeypatch.setattr(socket, "create_connection", fake_create_connection)
    connection = _PinnedHTTPSConnection(
        "galaxy.example.org", pinned_ip="93.184.216.34",
        context=FakeTLSContext(), timeout=3,
    )
    connection.connect()
    assert observed["address"] == ("93.184.216.34", 443)
    assert observed["server_hostname"] == "galaxy.example.org"
