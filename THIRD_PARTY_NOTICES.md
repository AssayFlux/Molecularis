# Third-party notices and license boundaries

Molecularis project-authored source is offered under Apache-2.0, subject to the repository LICENSE and applicable notices. Third-party components retain their own licenses; they are not relicensed by Molecularis.

## Optional Python components

The core package declares no mandatory runtime dependencies. The following packages are resolved and installed separately when a user selects an optional extra.

| Extra | Package(s) | Observed direct version in CI | Preliminary license/notice status |
|---|---|---:|---|
| model | PyTorch | 2.15.0 | Multi-license distribution; inspect exact wheel notices and bundled third-party components |
| agentics | jsonschema and format dependencies | 4.26.0 | MIT metadata for jsonschema; verify the exact transitive closure |
| docking | AutoDock Vina | 1.2.7 | Upstream Apache-2.0; exact package and dependency closure still require review |
| md | OpenMM | 8.6.1 | Component-specific MIT and LGPL terms; platform-dependent native components |
| sequence | Biopython, Biotite, Parasail | 1.88, 1.6.0, 1.3.4 | Biopython License Agreement / selected BSD-3 dual-licensed files; verify exact modules and notices |
| genomics | pysam | 0.24.1 | MIT package metadata; bundled HTSlib/samtools notices require review |
| chemistry | RDKit | 2026.9.3 | BSD-3-Clause package metadata; bundled native components require review |

The versions above are the direct versions observed in the isolated optional-profile CI jobs. This table is a technical inventory, not a legal determination. Optional dependencies are installed separately by pip and are not intentionally vendored in the core wheel or source distribution.

## AutoDock Vina example fixtures

The following repository test fixtures are byte-for-byte copies from the AutoDock Vina v1.2.7 repository:

- `validation/fixtures/vina/1iep_receptor.pdbqt` — upstream path `example/basic_docking/solution/1iep_receptor.pdbqt`; Git blob SHA-1 `aa63f0da2ab4ca2772dc011241e451ded256d2d2`.
- `validation/fixtures/vina/1iep_ligand.pdbqt` — upstream path `example/basic_docking/solution/1iep_ligand.pdbqt`; Git blob SHA-1 `e3f73c0e6ed9a5c5ddda3e7df271b2351cfda0f3`.

Source repository: https://github.com/forlilab/AutoDock-Vina  
Pinned tag/commit: `v1.2.7` / `8eb40404f4f45608acb3b01427587ac049f27c1f`. The upstream LICENSE at that commit is Apache-2.0: https://github.com/forlilab/AutoDock-Vina/blob/8eb40404f4f45608acb3b01427587ac049f27c1f/LICENSE.

The underlying PDB 1IEP structure is made available by RCSB PDB under CC0 1.0; see https://www.rcsb.org/structure/1IEP and https://www.rcsb.org/pages/usage-policy. The fixtures are excluded from the curated software ZIP and the Python sdist, but are retained in the public Git repository for the optional Vina engine smoke test.

## PDB sequence fixtures

`validation/fixtures/protein/pdb-seqres-reference.fasta` contains sequence records for PDB 1CRN and 1UBQ. RCSB PDB archive data is CC0 1.0 Universal; cite the original structures and PDB identifiers where applicable. See [fixture provenance](validation/fixtures/README.md).

## Important

This notice is an inventory, not legal advice or blanket legal clearance. Any future binary/source distribution that copies third-party packages, native libraries, model files or datasets must include the exact required notices and be reviewed independently. Do not assume that every optional extra is Apache-2.0 licensed.
