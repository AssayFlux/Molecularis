# Stage 4–5 reference validation addendum (2026-12-03)

This addendum records executable comparisons added to the all-extras test suite.
It deliberately scopes biological truth-set claims to the data actually pinned.

## Stage 4 — independent algorithmic references

Added `tests/test_biological_truth_sets.py` checks:
- exhaustive codon-table parity for every configured Molecularis genetic code
  against Biopython's NCBI genetic-code tables (64 codons per table, including
  start/stop set agreement);
- global Needleman–Wunsch score parity against Biopython `PairwiseAligner`
  with explicitly matched global mode and linear gap penalties;
- protein molecular-mass parity against Biopython `ProteinAnalysis` on pinned
  PDB-derived sequences;
- Tanimoto similarity parity against RDKit bit-vector similarity with identical
  bit membership and intersection/union semantics;
- rigid-body superposition RMSD parity against Biotite on a fixed four-point
  coordinate fixture, with coordinates and atom correspondence held constant.

The independent package is installed by the existing all-extras sequence profile.
These checks must run in that profile; core installations may skip them because
Biopython is an optional adapter. No tolerances are widened after observing results.

## Stage 5 — public biological sequence truth-set

A small immutable protein-sequence fixture is derived from the PDB SEQRES records
for two public structures: crambin (1CRN, chain A; 46 residues) and human ubiquitin
(1UBQ, chain A; 76 residues). The manifest is
`validation/manifests/pdb-seqres-protein-reference.json`.

- Source: Worldwide Protein Data Bank / RCSB PDB.
- Data license: CC0 1.0 Universal, which permits redistribution and reuse.
- Canonical source pages: https://www.rcsb.org/structure/1CRN and
  https://www.rcsb.org/structure/1UBQ.
- Fixture: `validation/fixtures/protein/pdb-seqres-reference.fasta`.
- Each sequence is checked against its pinned expected sequence and SHA-256.
- Molecularis length and average molecular mass are compared with independent
  Biopython ProteinAnalysis; absolute tolerance is 0.05 Da.

### Interpretation and limitations

This is a real, version-pinned public biological sequence reference for the
protein sequence/descriptor path. It is **not** a broad benchmark of all 14
Molecularis domains. It does not validate folding, function, binding, ADMET,
variant calling, RNA folding, simulation force fields, clinical recommendations,
or biological accuracy outside these two protein sequences. PDB SEQRES is the
deposited polymer sequence and can include residues absent from resolved atomic
coordinates.

Stage 5 therefore moves from pending to **partial / demonstrated for the protein
sequence and molecular-mass sub-scope only**. Other domain truth sets remain
pending and must not inherit this result.
