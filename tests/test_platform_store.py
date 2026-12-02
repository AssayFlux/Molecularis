from __future__ import annotations

import hashlib
import io
from contextlib import contextmanager
from concurrent.futures import ThreadPoolExecutor

import pytest

from molecularis.platform import ArtifactStore, Budget
from molecularis.platform.contracts import ArtifactNotFound, ConflictError, IntegrityError, ResourceLimitError


def test_ingest_deduplicates_blob_and_preserves_distinct_artifact_identity(tmp_path):
    store = ArtifactStore(tmp_path)
    first = store.ingest(b"abc", metadata={"kind": "sequence", "score": 1.5})
    second = store.ingest(b"abc", metadata={"kind": "reference"})
    assert first.digest == hashlib.sha256(b"abc").hexdigest()
    assert first.artifact_id != second.artifact_id
    assert store.get(first.artifact_id).size_bytes == 3
    assert b"".join(store.read(first.artifact_id)) == b"abc"


def test_stream_ingest_and_parent_lineage(tmp_path):
    store = ArtifactStore(tmp_path)
    parent = store.ingest(b"parent")
    child = store.ingest(io.BytesIO(b"child"), parents=[parent.artifact_id])
    assert store.get(child.artifact_id).parents == (parent.artifact_id,)


def test_reject_missing_parent_and_budget_overflow(tmp_path):
    store = ArtifactStore(tmp_path)
    with pytest.raises(ArtifactNotFound):
        store.ingest(b"x", parents=["missing"])
    with pytest.raises(ResourceLimitError):
        store.ingest([b"123", b"456"], budget=Budget(max_bytes=5))


def test_exact_and_numeric_range_indexes(tmp_path):
    store = ArtifactStore(tmp_path)
    a = store.ingest(b"a", metadata={"kind": "protein", "score": 0.2})
    store.ingest(b"b", metadata={"kind": "rna", "score": 0.8})
    exact = store.find_exact("kind", "protein")
    ranged = store.find_range("score", minimum=0.1, maximum=0.5)
    assert [x["artifact_id"] for x in exact.items] == [a.artifact_id]
    assert [x["artifact_id"] for x in ranged.items] == [a.artifact_id]
    assert exact.complete and ranged.exact


def test_query_limit_is_explicitly_incomplete(tmp_path):
    store = ArtifactStore(tmp_path)
    for i in range(4):
        store.ingest(str(i).encode(), metadata={"group": "x"})
    result = store.find_exact("group", "x", limit=2)
    assert len(result.items) == 2
    assert result.complete is False
    assert result.next_offset == 2


def test_audit_reports_integrity_and_does_not_delete_orphans(tmp_path):
    store = ArtifactStore(tmp_path)
    artifact = store.ingest(b"good")
    path = store._blob_path(artifact.digest)
    path.write_bytes(b"bad")
    with pytest.raises(IntegrityError):
        store.get(artifact.artifact_id)
    report = store.audit()
    assert report["failures"] == [artifact.artifact_id]
    assert path.exists()


def test_metadata_rejects_non_json_values(tmp_path):
    store = ArtifactStore(tmp_path)
    with pytest.raises((TypeError, ValueError)):
        store.ingest(b"x", metadata={"not_json": object()})


def test_query_pages_are_bound_to_a_stable_snapshot(tmp_path):
    store = ArtifactStore(tmp_path)
    store.ingest(b'first', metadata={'kind': 'protein'})
    first = store.find_exact('kind', 'protein', limit=1)
    assert first.complete is True
    store.ingest(b'later', metadata={'kind': 'protein'})
    next_page = store.find_exact('kind', 'protein', limit=1, offset=1, snapshot_id=first.snapshot_id)
    assert next_page.items == ()
    assert next_page.complete is True


def test_query_rejects_invalid_pagination_arguments(tmp_path):
    store = ArtifactStore(tmp_path)
    with pytest.raises(Exception):
        store.find_exact('kind', 'protein', offset=-1)
    with pytest.raises(Exception):
        store.find_exact('kind', 'protein', snapshot_id='invalid')

def test_query_pages_continue_within_the_same_snapshot(tmp_path):
    store = ArtifactStore(tmp_path)
    expected = [store.ingest(str(i).encode(), metadata={'group': 'same'}) for i in range(3)]
    page1 = store.find_exact('group', 'same', limit=2)
    assert page1.complete is False
    assert page1.next_offset == 2
    store.ingest(b'after-snapshot', metadata={'group': 'same'})
    page2 = store.find_exact('group', 'same', limit=2, offset=page1.next_offset,
                             snapshot_id=page1.snapshot_id)
    assert page2.complete is True
    assert {item['artifact_id'] for item in page1.items + page2.items} == {
        item.artifact_id for item in expected
    }


def test_backup_restore_round_trip_preserves_artifacts_lineage_and_runs(tmp_path):
    store = ArtifactStore(tmp_path / "live")
    parent = store.ingest(b"parent", metadata={"kind": "source"})
    child = store.ingest(b"child", parents=[parent.artifact_id])
    store.record_run(run_id="backup-run", service_id="test", operation="test:backup",
                     status="succeeded", inputs=[parent.artifact_id],
                     outputs=[child.artifact_id], evidence={"verified": True})
    backup_dir = tmp_path / "backup"
    manifest = store.backup(backup_dir)
    assert manifest["artifact_count"] == 2
    restored = ArtifactStore.restore(backup_dir, tmp_path / "restored")
    assert restored.audit()["failures"] == []
    assert b"".join(restored.read(parent.artifact_id)) == b"parent"
    assert restored.get(child.artifact_id).parents == (parent.artifact_id,)
    assert restored.get_run("backup-run")["evidence"]["verified"] is True


def test_backup_refuses_overwrite_and_backup_inside_live_store(tmp_path):
    store = ArtifactStore(tmp_path / "live")
    store.ingest(b"data")
    backup = tmp_path / "backup"
    store.backup(backup)
    with pytest.raises(Exception):
        store.backup(backup)
    with pytest.raises(Exception):
        store.backup(tmp_path / "live" / "nested-backup")


def test_restore_rejects_tampered_catalog_and_objects(tmp_path):
    store = ArtifactStore(tmp_path / "live")
    store.ingest(b"payload")
    backup = tmp_path / "backup"
    store.backup(backup)
    object_path = next((backup / "objects" / "sha256").glob("*/*"))
    object_path.write_bytes(b"tampered")
    with pytest.raises(IntegrityError):
        ArtifactStore.restore(backup, tmp_path / "restored")
    assert not (tmp_path / "restored").exists()


def test_restore_rejects_modified_catalog(tmp_path):
    store = ArtifactStore(tmp_path / "live")
    store.ingest(b"payload")
    backup = tmp_path / "backup"
    store.backup(backup)
    with (backup / "catalog.sqlite3").open("ab") as stream:
        stream.write(b"tamper")
    with pytest.raises(IntegrityError):
        ArtifactStore.restore(backup, tmp_path / "restored")


def test_backup_reports_missing_or_corrupt_source_blob(tmp_path):
    store = ArtifactStore(tmp_path / "live")
    artifact = store.ingest(b"payload")
    store._blob_path(artifact.digest).write_bytes(b"corrupt")
    with pytest.raises(IntegrityError):
        store.backup(tmp_path / "backup")
    assert not (tmp_path / "backup").exists()



def test_approval_consumption_is_atomic_unique_and_backup_preserved(tmp_path):
    store = ArtifactStore(tmp_path / "live")
    digest = hashlib.sha256(b"canonical-approval").hexdigest()
    store.consume_approval(
        approval_id="approval-once", principal_id="reviewer",
        payload_sha256=digest,
    )
    with pytest.raises(ConflictError, match="already been consumed"):
        store.consume_approval(
            approval_id="approval-once", principal_id="reviewer",
            payload_sha256=digest,
        )

    backup = tmp_path / "backup"
    store.backup(backup)
    restored = ArtifactStore.restore(backup, tmp_path / "restored")
    with pytest.raises(ConflictError, match="already been consumed"):
        restored.consume_approval(
            approval_id="approval-once", principal_id="reviewer",
            payload_sha256=digest,
        )


def test_approval_id_cannot_be_reused_by_another_principal(tmp_path):
    store = ArtifactStore(tmp_path)
    digest = hashlib.sha256(b"approval").hexdigest()
    store.consume_approval(
        approval_id="approval-global-unique", principal_id="reviewer-A",
        payload_sha256=digest,
    )
    with pytest.raises(ConflictError):
        store.consume_approval(
            approval_id="approval-global-unique", principal_id="reviewer-B",
            payload_sha256=digest,
        )



def test_ingest_crash_after_blob_publish_leaves_auditable_orphan(tmp_path, monkeypatch):
    store = ArtifactStore(tmp_path)
    original_session = store._session

    @contextmanager
    def fail_catalog_insert():
        with original_session() as connection:
            class FailingConnection:
                def execute(self, sql, *args, **kwargs):
                    if sql.lstrip().upper().startswith("INSERT INTO ARTIFACTS"):
                        raise OSError("injected crash at catalog publication boundary")
                    return connection.execute(sql, *args, **kwargs)

                def __getattr__(self, name):
                    return getattr(connection, name)

            yield FailingConnection()

    monkeypatch.setattr(store, "_session", fail_catalog_insert)
    with pytest.raises(OSError, match="injected crash"):
        store.ingest(b"crash-boundary-payload")
    monkeypatch.setattr(store, "_session", original_session)

    report = store.audit()
    assert report["ok"] is True
    assert len(report["orphan_digests"]) == 1
    assert report["temporary_files"] == []



def test_concurrent_approval_consumption_allows_exactly_one_winner(tmp_path):
    store = ArtifactStore(tmp_path)
    digest = hashlib.sha256(b"concurrent-approval").hexdigest()

    def consume():
        try:
            store.consume_approval(
                approval_id="one-winner", principal_id="reviewer",
                payload_sha256=digest,
            )
            return "consumed"
        except ConflictError:
            return "rejected"

    with ThreadPoolExecutor(max_workers=2) as pool:
        outcomes = list(pool.map(lambda _: consume(), range(2)))
    assert sorted(outcomes) == ["consumed", "rejected"]


def test_ingest_rejects_same_size_corrupt_existing_content_addressed_blob(tmp_path):
    store = ArtifactStore(tmp_path)
    first = store.ingest(b"good")
    path = store._blob_path(first.digest)
    path.write_bytes(b"evil")
    with pytest.raises(IntegrityError, match="digest verification"):
        store.ingest(b"good")
    assert path.read_bytes() == b"evil"
