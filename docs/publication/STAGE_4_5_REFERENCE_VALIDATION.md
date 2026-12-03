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

## Stage 4 reference inventory and pinned environment

The all-extras CI installs the independent reference set from
`validation/requirements-reference.txt` after installing Molecularis extras:

| Reference | Pinned version | Molecularis comparison | Equivalence controls |
|---|---:|---|---|
| Biopython | 1.88 | genetic-code tables, global alignment, protein average molecular mass | NCBI table IDs; 64 codons; global mode and linear gap scores; free linear peptide convention |
| Biotite | 1.6.0 | rigid-body superposition RMSD | same four coordinates, atom order, correspondence and Å units |
| RDKit | 2026.9.3 | Tanimoto similarity | identical explicit bit positions and intersection/union definition |

The test suite also contains analytic or hand-computed references for
Michaelis–Menten values, DNA reverse-complement/transcription invariants,
k-mer window conservation, alignment traceback reconstruction and score,
structure rigid-transform invariance, contig N50/GC, Jukes–Cantor distance,
Newick patristic distances, CPM normalization, Shannon entropy, simulation
energy statistics and molecular graph formula/connectivity.

A Stage 4 result is scoped to the algorithms and parameter domains actually covered by these comparisons. It does not validate every advertised algorithm, a molecular-dynamics force field, docking accuracy, RNA folding, clinical interpretation, or all A–N domains. On 2026-12-03, seven independent reference runners passed in clean-checkout CI: genetic code (Biopython), structure (Bio.PDB/NumPy), phylogeny (Biopython), Michaelis–Menten fitting (SciPy), NB2 omics fitting (SciPy), oral PK ODE (SciPy) and molecular graph/SDF (RDKit). The exact claim-to-reference scope and limitations are mapped in `STAGE_3_7_COMPLETION_EVIDENCE_2026-12-03.md`. Stage 4 is complete for that bounded paper claim set only; any additional algorithmic claim requires its own reference.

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

Stage 5 is **complete for the declared paper claim scope only**: the fixture manifest, checksums, independent method, tolerance and executable tests are present for protein sequence, length and molecular mass on these two PDB records. The overall biological truth-set matrix for the complete A–N workbench remains **partial** because other domain truth sets remain pending and must not inherit this result.
