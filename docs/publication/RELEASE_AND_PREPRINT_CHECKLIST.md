# Software release and preprint readiness checklist

This checklist is for the first Molecularis software paper. It does not certify journal acceptance or scientific validity.

## A. Freeze the evidence

- [ ] Review all seven stages in [SEVEN_STAGE_TEST_STRATEGY.md](SEVEN_STAGE_TEST_STRATEGY.md); record PASS / PARTIAL / PENDING with artifact links for the exact commit.
- [ ] Do not claim biological accuracy unless the relevant Stage 5 truth-set manifests and metrics are complete.
- [ ] Do not claim performance unless Stage 6 raw repeated measurements and environment metadata are archived.

- [ ] Select the exact paper commit; do not freeze ongoing development on CORE.
- [ ] Create a separate release branch and immutable version tag after tests pass.
- [ ] Record commit SHA, tag, package version and date in the manuscript.
- [ ] Re-run the full CI suite on that exact commit and retain the run URL.
- [ ] Verify all links, schemas, optional dependencies and installation commands.

## B. Demonstrate research utility

- [ ] Choose two or three end-to-end workflows that run from a clean checkout.
- [ ] Use only synthetic or explicitly public, permission-cleared data.
- [ ] Include inputs, commands, outputs, hashes, schemas and provenance.
- [ ] Compare selected scientific calculations to independent references.
- [ ] Add bounded benchmarks with environment, repetitions and raw results.
- [ ] Clearly separate engineering tests from scientific validation.

## C. Improve repository metadata

- [ ] Confirm Apache-2.0 rights and third-party license compatibility.
- [ ] Review all bundled data, model weights, examples and external adapters.
- [ ] Ensure README installation and quick-start steps work from a clean environment.
- [ ] Add contribution instructions and a changelog.
- [ ] Verify CITATION.cff author, title, version and citation guidance.
- [ ] Add a versioned release and archive it in a DOI repository such as Zenodo.
- [ ] Add a software paper citation once the manuscript is public.

## D. Manuscript

- [ ] Complete related-work review with primary references.
- [ ] Complete contribution-to-evidence matrix.
- [ ] Replace every placeholder with measured, reproducible results.
- [ ] Check all figures, tables, references and claims against the tagged release.
- [ ] Include P0/P4/P5 limitations and responsible-use boundaries.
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
- Independent scientific benchmarks and reproducible end-to-end demonstrations are not yet complete.
- P5 documentation says no dataset bytes or real training run are present and its CI was pending at the time that document was written.
- No journal acceptance or publication date can be guaranteed.
