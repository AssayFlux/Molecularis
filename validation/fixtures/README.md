# Validation fixture provenance

## Protein sequence reference

`protein/pdb-seqres-reference.fasta` contains the SEQRES polymer sequences for:
- PDB 1CRN, chain A (Crambin), 46 amino acids.
- PDB 1UBQ, chain A (Ubiquitin), 76 amino acids.

The source records are from the Protein Data Bank (PDB). RCSB PDB states that archive data files are made available under the CC0 1.0 Universal Public Domain Dedication. Original structure authors and PDB identifiers should still be cited where applicable.

## AutoDock Vina 1IEP fixture

`vina/1iep_receptor.pdbqt` and `vina/1iep_ligand.pdbqt` are prepared PDBQT-format test inputs representing the 1IEP C-Abl kinase domain / STI-571 complex. The underlying PDB entry is available at https://www.rcsb.org/structure/1IEP. The PDB archive data is CC0 1.0 under the RCSB/wwPDB usage policy.

These are prepared/derived test representations, not untouched PDB archive files. The exact conversion/protonation toolchain and parameter settings were not recoverable from the current repository metadata during this audit. Therefore, the fixture files are retained as test inputs with their upstream structural provenance recorded, but their preparation reproducibility is not claimed. A future regenerated fixture should record tool names, exact versions, commands, source-file checksum and output checksum.

## Synthetic examples

Sequence and structure examples under `sequence/` and `services/*/data/` are project test/example material unless their individual file says otherwise. They are not approved biological reference datasets merely because they use scientific file formats.

## Data license and citation

- RCSB PDB usage policy: https://www.rcsb.org/pages/usage-policy
- 1IEP entry: https://www.rcsb.org/structure/1IEP
- PDB citation policy: https://www.rcsb.org/pages/policies

RCSB PDB encourages attribution to the original structure authors and citation of the PDB entry. CC0 status of the underlying PDB archive does not establish provenance for unrelated images, logos, software, conversion tools or any non-PDB content in this repository.
