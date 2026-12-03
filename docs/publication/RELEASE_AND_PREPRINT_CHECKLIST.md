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
- [ ] Independent clean-runner reproduction for the latest documentation-refresh head is not yet complete: [run #30](https://github.com/AssayFlux/Molecularis/actions/runs/47124326025) was cancelled. The prior candidate's independent run [#24](https://github.com/AssayFlux/Molecularis/actions/runs/47115718768) passed on the earlier commit; it does not replace a successful rerun for the current head.
- [x] Verify latest publication evidence ZIP digest and internal manifests: all-optional artifact 19/19; independent-runner artifact 14/14. The two run-metadata records identify the same tested publication commit.
- [ ] Verify all links, schemas, optional dependencies and installation commands.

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
- [ ] Add contribution instructions and a changelog.
- [x] Verify CITATION.cff author, title, version and citation guidance; Md Safarujjaman's ORCID is recorded as `https://orcid.org/0009-0003-0132-332X`.
- [ ] Add a versioned GitHub release and archive the exact tag in a DOI repository such as Zenodo.
- [ ] Add a software paper citation once the manuscript is public.

## D. Manuscript

- [ ] Final citation audit. The draft has initial related-work references, but its own note states that primary citations for each algorithm, reference implementation and dataset still need to be added and verified against implementation versions.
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
- Immutable version tag/release, persistent DOI archive, archive checksum verification, post-tag CI, third-party license review, final citation audit and journal-specific eligibility checks remain pending. The independent second-environment rerun passed for the prior publication candidate; the latest documentation commits require a fresh CI and independent-runner pass. Stage 7 is partial, not release-complete. No journal acceptance or publication date can be guaranteed.
