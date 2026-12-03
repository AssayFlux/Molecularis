# Software release and preprint readiness checklist

This checklist is for the first Molecularis software paper. It does not certify journal acceptance or scientific validity.

## A. Freeze the evidence

- [x] Review all seven stages in [SEVEN_STAGE_TEST_STRATEGY.md](SEVEN_STAGE_TEST_STRATEGY.md); record implemented/partial scope and exact evidence links in [Stage 3–7 completion evidence](STAGE_3_7_COMPLETION_EVIDENCE_2026-12-03.md).
- [x] Biological claims are restricted to the two PDB protein sequence/length/molecular-mass records; all other A–N domains remain explicitly unvalidated.
- [x] Bounded 14-domain synthetic scaling measurements, raw JSON, SVG, environment and dispersion statistics are archived in the CI evidence artifacts; no speed-superiority claim is made.

- [x] Record the historical publication-preparation evidence commit `1cfa21f2153614a1599b32ecf3acc2fb3dd3890a`; it is not the current `Publication/Software/001` branch head. Keep CORE independently maintained.
- [ ] Create a separate release branch and immutable version tag after tests pass.
- [ ] Record commit SHA, tag, package version and date in the manuscript.
- [x] Latest branch-head all-extras CI before this documentation refresh passed: publication branch [47115718762](https://github.com/AssayFlux/Molecularis/actions/runs/47115718762), CORE [47115400657](https://github.com/AssayFlux/Molecularis/actions/runs/47115400657); both 6/6 jobs. Strict evaluator: 1,032 publication tests and 1,035 CORE tests, no skips; 162 focused checks each.
- [x] Latest publication candidate commit `26a0768a303bb5a1e0d95712b8eee294294124b7` passed CI [#943](https://github.com/AssayFlux/Molecularis/actions/runs/47133629792) and independent Ubuntu 24.04 / Python 3.12 reproduction [#34](https://github.com/AssayFlux/Molecularis/actions/runs/47133629751); both identify the same exact commit.
- [x] Later branch head `8b2cd15007029493dceedbbc999f7da80cc3fb6a` was compared with the code-evidence candidate: five commits ahead, four files changed, all documentation/metadata (`.zenodo.json`, `CITATION.cff`, manuscript and checklist). CI [#948](https://github.com/AssayFlux/Molecularis/actions/runs/47136712577) passed all 6 jobs; independent Ubuntu 24.04 / Python 3.12 reproduction [#39](https://github.com/AssayFlux/Molecularis/actions/runs/47136712593) passed.
- [x] Downloaded latest branch-head artifacts and verified GitHub ZIP SHA-256 digests plus internal manifests: publication ZIP `c45bf4b427162909862ee3c2987f8653bb4fb2e5c7dbb0e71be9ad2557a5eaa7` (19/19 manifest entries); independent ZIP `f746f2eba126401a1cffec4beaffc69888c1a54eb91b6872adeb09402cf40644` (14/14 manifest entries). Both metadata files identify exact commit `8b2cd15007029493dceedbbc999f7da80cc3fb6a`; `scientific_validation: false`.
- [x] Download and verify latest evidence artifacts: publication ZIP digest `6028e77e8a430c433e1d136f11541899d158610fb0207054f681aa0e3ea49c83` and internal manifest 19/19; independent ZIP digest `3ddba3ccf260b528d700aa3ac2600a613a33256d0a51e7166e87b8d00ba72a1e` and internal manifest 14/14. Both run-metadata records identify commit `26a0768a303bb5a1e0d95712b8eee294294124b7`.
- [ ] Verify all links, schemas, optional dependencies and installation commands from a clean user environment; current workflow success is not a substitute for this user-facing check.

## B. Demonstrate research utility

- [x] Three clean-checkout demonstrations run: Sequence, first-order Kinetics and two cross-domain artifact handoffs.
- [ ] Use only synthetic or explicitly public, permission-cleared data.
- [x] Inputs, commands, outputs, schemas, artifact lineage and SHA-256 checksums are included in CI evidence artifacts.
- [x] Seventeen analytic checks and seven independent reference runners pass for the bounded paper claim set.
- [x] Repeated 14-domain synthetic scaling suite and matched sequence comparator run with environment, dispersion and raw JSON/SVG.
- [x] Manuscript and evidence reports explicitly separate engineering, algorithmic reference checks and the narrow biological truth-set scope.

## C. Improve repository metadata

- [ ] Complete third-party license and data/model rights review. The checked-in source SPDX SBOM has 29 entries: 28 `NOASSERTION` and one Biopython-specific `LicenseRef`. The downloaded runtime SBOM has 1,310 entries, all `NOASSERTION` for declared/concluded license; 1,268 contain unverified metadata hints and 42 do not. This does not establish compatibility.
- [ ] Review all bundled data, model weights, examples and external adapters.
- [ ] Ensure README installation and quick-start steps work from a clean environment.
- [x] Contribution instructions and a changelog are present.
- [x] Verify CITATION.cff author, title, version and citation guidance; Md Safarujjaman's ORCID is recorded as `https://orcid.org/0009-0003-0132-332X`.
- [x] Add Zenodo deposit metadata (`.zenodo.json`) and a step-by-step DOI deposit procedure ([ZENODO_DOI_DEPOSIT_GUIDE.md](ZENODO_DOI_DEPOSIT_GUIDE.md)). [ ] Enable the Zenodo GitHub integration, publish the approved release and verify the minted DOI.
- [ ] Add a software paper citation once the manuscript is public.

## D. Manuscript

- [x] Confirm author affiliation: Independent Researcher (author-approved on 2026-12-03).

- [ ] Final citation-to-code audit. References [7–18] now add primary algorithm, software and PDB-record sources. CI #948's captured all-extras freeze records Biopython 1.88, SciPy 1.17.1, NumPy 2.4.6, Biotite 1.6.0 and RDKit 2026.9.3 (Python 3.11.18); the independent runner used Python 3.12.16. The line-by-line implementation mapping, independent-runner package versions, PDB fixture provenance and NB2/Michaelis–Menten formulation checks remain to be verified.
- [x] Contribution-to-evidence matrix exists and maps claims to evidence and limitations; re-check against the final tagged release before submission.
- [x] Replace the identified future-tense placeholders in the architecture sections with the implemented and evaluated scope. Final tagged-release tables, figures and journal-specific formatting remain pending.
- [ ] Check all figures, tables, references and claims against the tagged release.
- [x] Include P0/P5 limitations and responsible-use boundaries in the working draft; re-check the exact release candidate before submission.
- [ ] Check target journal's current scope, review process, author eligibility, fees and preprint policy.

## E. Preprint and journal route

- [ ] Confirm the selected preprint server accepts software-methods manuscripts and the relevant license.
- [ ] Check whether a preprint is compatible with the target journal's prior-publication policy.
- [ ] Upload the exact manuscript and cite the archived software release.
- [ ] Submit to a peer-reviewed journal only when its eligibility criteria are met.
- [ ] Do not describe a preprint DOI as peer-reviewed publication or journal acceptance.

## Current known blockers

- JOSS eligibility requires a sustained public development history and evidence of research use; check the current official criteria immediately before submission.
- Current visible public commit history is too recent to assume that any minimum history requirement is met.
- P0 remains NOT ACCEPTED / OPEN.
- Broader independent biological truth sets and expert review remain pending for domains outside the two-record protein scope.
- P5 remains outside Paper 01 claims: no dataset bytes have been acquired/ingested and no real training run is claimed. The P5 engineering tests pass as part of CI.
- Immutable version tag/release, persistent DOI archive, post-tag CI, third-party license/data/model rights review, final citation-to-code audit, journal-specific eligibility checks remain pending. The code-evidence candidate's independent second-environment rerun and artifact internal checksums pass; the later documentation/metadata branch head also passed CI and independent reproduction with freshly downloaded and checksum-verified artifacts. Stage 7 is partial, not release-complete. No journal acceptance or publication date can be guaranteed.


## Verification after documentation refresh

The manuscript and checklist were updated after CI #948 / independent reproduction #39 to record those results and their verified artifacts. A Zenodo deposit procedure was added afterward. These subsequent documentation commits have not yet been confirmed by a new CI run; do not label the current branch head as freshly tested until that run is available.
