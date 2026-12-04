"""Build a deterministic, curated software-only archive for release/Zenodo.

The archive intentionally excludes repository artwork, personal signature assets,
raw validation fixtures and unrelated development material. It includes the
built wheel/sdist plus the software-facing metadata and release documentation.
"""
from __future__ import annotations

import hashlib
import json
import tomllib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / "dist"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    version = project["version"]
    wheel = sorted(DIST.glob(f"*{version}*.whl"))
    sdist = sorted(DIST.glob(f"*{version}*.tar.gz"))
    if len(wheel) != 1 or len(sdist) != 1:
        raise SystemExit("Expected exactly one version-matched wheel and source distribution.")

    selected = [
        "README.md",
        "LICENSE",
        "THIRD_PARTY_NOTICES.md",
        "CITATION.cff",
        ".zenodo.json",
        "docs/publication/README.md",
        "docs/publication/RELEASE_AND_PREPRINT_CHECKLIST.md",
        "docs/publication/DEPENDENCY_LICENSE_REVIEW.md",
        "docs/publication/ZENODO_DOI_DEPOSIT_GUIDE.md",
        "validation/fixtures/README.md",
    ]
    payload: dict[str, bytes] = {}
    for relative in selected:
        path = ROOT / relative
        if not path.is_file():
            raise SystemExit(f"Required release documentation missing: {relative}")
        payload[relative] = path.read_bytes()
    for path in wheel + sdist:
        payload[f"packages/{path.name}"] = path.read_bytes()

    lines = [f"{sha256(data)}  {name}" for name, data in sorted(payload.items())]
    payload["SHA256SUMS"] = ("\n".join(lines) + "\n").encode("utf-8")
    output = DIST / f"molecularis-software-release-{version}.zip"
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, data in sorted(payload.items()):
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)
    with zipfile.ZipFile(output) as archive:
        names = archive.namelist()
        if any(name.startswith("Assets/") or "signature" in name.lower() for name in names):
            raise SystemExit("Curated release bundle unexpectedly contains repository artwork/personal signature.")
        if any(name.endswith((".pdbqt", ".pdb", ".cif", ".fasta")) for name in names):
            raise SystemExit("Curated release bundle unexpectedly contains raw validation datasets.")
        if "SHA256SUMS" not in names:
            raise SystemExit("Release bundle checksum manifest missing.")
    print(f"Created {output} ({output.stat().st_size} bytes, {len(payload)} entries).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
