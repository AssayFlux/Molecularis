# Validation fixture provenance

## Protein sequence reference

`protein/pdb-seqres-reference.fasta` contains the SEQRES polymer sequences for:
- PDB 1CRN, chain A (Crambin), 46 amino acids.
- PDB 1UBQ, chain A (Ubiquitin), 76 amino acids.

The source records are from the Protein Data Bank (PDB). RCSB PDB states that archive data files are made available under the CC0 1.0 Universal Public Domain Dedication. Original structure authors and PDB identifiers should still be cited where applicable.

## AutoDock Vina 1IEP fixtures

`vina/1iep_receptor.pdbqt` and `vina/1iep_ligand.pdbqt` are byte-for-byte copies of the AutoDock Vina v1.2.7 example fixtures from the exact upstream commit below:

- Upstream repository: https://github.com/forlilab/AutoDock-Vina
- Tag: `v1.2.7`
- Commit: `8eb40404f4f45608acb3b01427587ac049f27c1f`
- Receptor source: `example/basic_docking/solution/1iep_receptor.pdbqt`
- Ligand source: `example/basic_docking/solution/1iep_ligand.pdbqt`
- Upstream Git blob SHA-1 (receptor): `aa63f0da2ab4ca2772dc011241e451ded256d2d2`
- Upstream Git blob SHA-1 (ligand): `e3f73c0e6ed9a5c5ddda3e7df271b2351cfda0f3`

The Molecularis fixture files have the same Git blob IDs and byte sizes as those exact upstream files, confirming byte-for-byte identity. The upstream AutoDock Vina repository's `LICENSE` at that commit is Apache License 2.0. See [the pinned upstream license](https://github.com/forlilab/AutoDock-Vina/blob/8eb40404f4f45608acb3b01427587ac049f27c1f/LICENSE) and the attribution entry in [THIRD_PARTY_NOTICES.md](../../THIRD_PARTY_NOTICES.md).

The underlying 1IEP structural entry is the C-Abl kinase domain / STI-571 complex: https://www.rcsb.org/structure/1IEP. RCSB PDB archive data is CC0 1.0 under its usage policy. The fixture files are upstream-prepared PDBQT examples, not raw PDB archive files. Molecularis does not claim to have independently reproduced their preparation.

## Synthetic and project-authored examples

- `sequence/synthetic-reference.fasta` and `services/sequence/data/example-sequences.json` are project-authored synthetic sequence fixtures; they are not biological reference records.
- `services/structure/data/synthetic-structure.json` explicitly identifies itself as a synthetic fixture and makes no biological-reference claim.
- `services/molecular/data/glycine-backbone-fragment.molecule.json` and `water.molecule.json` are project-authored illustrative molecular examples, not PDB-derived experimental structures or biological truth-set references.

These files are test/example material only. Their presence does not establish experimental validity or a validated biological reference.

## Data license and citation

- RCSB PDB usage policy: https://www.rcsb.org/pages/usage-policy
- 1IEP entry: https://www.rcsb.org/structure/1IEP
- PDB citation policy: https://www.rcsb.org/pages/policies

RCSB PDB encourages attribution to the original structure authors and citation of the PDB entry. CC0 status of the underlying PDB archive does not establish provenance for unrelated images, logos, software, conversion tools or any non-PDB content in this repository.
