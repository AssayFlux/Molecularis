# Third-party notices and license status

Molecularis project-authored source is offered under Apache-2.0, subject to the repository LICENSE and applicable notices. This file records third-party components that may be installed through optional extras; their licenses remain separate and are not relicensed by Molecularis.

## Optional components

| Extra | Package(s) | License/notice status | Distribution policy |
|---|---|---|---|
| model | PyTorch | Multi-license distribution; inspect exact wheel notices | Not bundled; installed separately by user |
| agentics | jsonschema and format dependencies | MIT for jsonschema; transitive closure must be verified | Not bundled; installed separately by user |
| docking | AutoDock Vina | Apache-2.0 upstream; retain its license and notices | Not bundled; installed separately by user |
| md | OpenMM | Component-specific MIT and LGPL terms; platform-dependent | Not bundled; installed separately by user |
| sequence | Biopython, Biotite, Parasail | Biopython License Agreement / some BSD-3-Clause dual-licensed files; verify exact modules; others require exact release notice check | Not bundled; installed separately by user |
| genomics | pysam | MIT package metadata; bundled HTSlib/samtools components require notice review | Not bundled; installed separately by user |
| chemistry | RDKit | BSD-3-Clause package metadata; inspect bundled third-party notices | Not bundled; installed separately by user |

## Important

This notice is an inventory, not legal advice or a legal clearance. Molecularis does not bundle these optional dependencies in its core package. Users who install an optional dependency receive it under its own license and must follow the upstream terms. Any future binary or source distribution that copies third-party files must include the exact required notices and be reviewed independently. The project does not claim that optional extras are all Apache-2.0 licensed.
