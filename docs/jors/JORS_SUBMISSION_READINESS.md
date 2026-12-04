# JORS Submission Readiness

**Target:** Journal of Open Research Software (JORS), Software Metapaper  
**Preparation branch:** `Publication/Journal/JORS/001`  
**Software version:** 0.1.0  
**Zenodo DOI:** https://doi.org/10.5281/zenodo.24818428 (author-confirmed as verified)  
**Submission status:** Not submitted.

## Verified preparation

- [x] JORS Software Metapaper structure drafted: Overview, Availability and Reuse Potential, with acknowledgements, funding, competing interests and references.
- [x] Author name, ORCID, corresponding email and Independent Researcher affiliation recorded.
- [x] Manuscript claims are bounded: engineering verification is not represented as scientific, clinical, biological or security validation.
- [x] Software version 0.1.0 is available on GitHub and PyPI. PyPI trusted-publishing run [47332381396](https://github.com/AssayFlux/Molecularis/actions/runs/47332381396) uploaded wheel and source distribution successfully and generated a PyPI attestation.
- [x] GitHub release `Software-v0.1.0` remains the immutable software release. The GitHub release API reports the curated ZIP as 790,598 bytes with SHA-256 `c1addb2f477b4e43a3a5bf5bf96a38520fbb585a1c8551c43a4a72969c4b6c34`.
- [x] Author confirms Zenodo DOI https://doi.org/10.5281/zenodo.24818428 is verified; DOI is present in the manuscript, cover letter, README and `CITATION.cff`.
- [x] Numbered square-bracket in-text citations and a numbered reference list aligned to the published JORS Software Metapaper sample.
- [x] Five provisional reviewer candidates and public profile sources documented. They are not conflict-cleared.
- [x] Technical/provenance rights assessment documented in `JORS_RIGHTS_REVIEW.md`; it does not claim blanket legal clearance.
- [x] Cover letter and itemized handoff checklist prepared.
- [x] No manuscript figures or tables are currently included; therefore no figure files are required in this draft.

## Remaining gates before submission

- [ ] **Zenodo archive integrity:** download the file from the public Zenodo record, confirm filename and byte size, calculate SHA-256, and compare it with the GitHub release ZIP digest above. Record the observed values in `ZENODO_DEPOSIT.md`. The DOI is author-confirmed; the archive-byte comparison has not been completed in this audit.
- [ ] **Official template:** obtain the current official JORS Word or LaTeX template from the journal's submission page. The historical Word-template endpoint was inaccessible in this environment. The existing author-review DOCX/PDF are not certified exports from the current official template.
- [ ] **Final rendering:** convert the complete manuscript from the official template, inspect every page, verify headings, references, hyperlinks, author metadata, page breaks and any supplementary material. Keep the Markdown source as the editable canonical draft.
- [ ] **Author rights sign-off:** author confirms ownership/permission for project-authored source and manuscript text, fixture attribution, logo provenance and any remaining third-party material. The current rights review is technical/provenance evidence, not legal advice or legal clearance.
- [ ] **Reviewer clearance:** author checks each candidate for recent collaboration, shared grants, supervision, institutional/personal conflicts, editorial roles and JORS eligibility; then selects the final five. Public profile/contact details do not prove independence or willingness.
- [ ] **Author final approval:** author approves the final manuscript, author details, cover letter, declarations, reviewer suggestions and APC/waiver choice.
- [ ] **Submission authorization:** explicit author authorization is required before the manuscript is submitted. No submission has been made.

## Test and reproducibility evidence

The immutable release commit `7451ef55952a44852fda24bd7cc43568948c7b7f` passed its Engine CI and independent clean-runner reproduction checks. Earlier JORS branch heads also passed:
- Commit `fb45f7ed726bf65021190c85f44bcfd1ed6e6e35`: Engine CI run [47334595374](https://github.com/AssayFlux/Molecularis/actions/runs/47334595374), 14/14 jobs; independent reproduction [47334595359](https://github.com/AssayFlux/Molecularis/actions/runs/47334595359).
- Commit `4e9d0b23fa578fef8e85001d553ece91e82634a2`: Engine CI [47347960752](https://github.com/AssayFlux/Molecularis/actions/runs/47347960752), 14/14 jobs; independent reproduction [47347960733](https://github.com/AssayFlux/Molecularis/actions/runs/47347960733).

The most recent checks must be read against the exact final branch head after the last documentation edits. Documentation-only commits can trigger new runs; do not report an earlier successful run as if it tested a later SHA. Engineering CI does not establish scientific validity.

## JORS-specific requirements assessment

| Requirement | Assessment |
|---|---|
| Substantive research software contribution | Described in manuscript; editorial judgement remains with JORS |
| Public source repository and open licence | GitHub repository and Apache-2.0 identified |
| Public archive with persistent identifier | Zenodo DOI author-confirmed; file checksum comparison pending |
| Installation and versioning | PyPI 0.1.0 published; independent post-publication install smoke test recommended |
| JORS Software Metapaper structure | Drafted |
| Citation/reference style | Numbered square-bracket citations and numbered references aligned to the official JORS sample; final template proofing pending |
| Figures/tables | None currently included |
| Five reviewer suggestions | Candidate pool prepared; author conflict/eligibility checks pending |
| Cover letter | Draft prepared; final author approval and portal entry pending |
| Funding and competing interests | Statements included; author must reconfirm at submission |
| Author/contributor permissions | Final author confirmation pending |
| APC/waiver | Waiver request drafted; any waiver requires journal approval; author must confirm final terms |
| Submission | Not submitted |

## Release and package facts

- GitHub release: https://github.com/AssayFlux/Molecularis/releases/tag/Software-v0.1.0
- Zenodo DOI: https://doi.org/10.5281/zenodo.24818428
- PyPI: https://pypi.org/project/Molecularis/0.1.0/
- Install: `python -m pip install Molecularis==0.1.0`
- Project licence: Apache-2.0 for project-authored code; third-party materials retain their own licences and notices.

## Scope controls

- Fourteen service areas are not fourteen independently validated scientific tools.
- A passing test, synthetic demonstration or content hash is not scientific validation.
- The software DOI identifies the software release, not the journal article.
- Do not state that the manuscript is submitted, accepted or peer reviewed until JORS confirms those states.
- All work in this preparation cycle is confined to `Publication/Journal/JORS/001`. Do not merge into CORE or other publication branches without explicit approval.
