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
- [x] GitHub release `Software-v0.1.0` remains the immutable software release. The live GitHub Releases API reports the ZIP as 790,598 bytes with SHA-256 `c1addb2f477b4e43a3a5bf5bf96a38520fbb585a1c8551c43a4a72969c4b6c34`. The author separately selected historical checksum `bc62f7f738aed72e35f542ea99beb7669aa035e72aa7a31c93db93c1c9d0c01e`; it does not match the current API digest. The ZIP uploaded in this conversation is 790,643 bytes with SHA-256 `f95582beb1dbffb77a315a90b4063a6a78daa0ffa8f5aeca595f75b434a88763` and is a third distinct artifact.
- [x] Author confirms Zenodo DOI https://doi.org/10.5281/zenodo.24818428 is verified; DOI is present in the manuscript, cover letter, README and `CITATION.cff`.
- [x] Vancouver numerical references and parenthetical numeric in-text citations aligned to the current JORS author guidelines.
- [x] Five provisional reviewer candidates and public profile sources documented. They are not conflict-cleared.
- [x] Technical/provenance rights assessment documented in `JORS_RIGHTS_REVIEW.md`; it does not claim blanket legal clearance.
- [x] Cover letter and itemized handoff checklist prepared.
- [x] No manuscript figures or tables are currently included; therefore no figure files are required in this draft.

## Remaining gates before submission

- [ ] **Zenodo archive identity (blocking):** download the actual file from the public Zenodo record, record filename/size/SHA-256, and establish whether it matches the current GitHub asset digest or the historical author-selected checksum. The uploaded conversation ZIP is not byte-identical to the current GitHub asset. See `ZENODO_DEPOSIT.md`. The DOI itself is author-confirmed.
- [x] **Template structure:** author supplied the complete JORS Software Paper template text; the manuscript has been checked against its three-part structure and required fields. [ ] **Official file export:** if the journal requires a specific Word/LaTeX file, provide/download that current blank file and export the final paper into it. Existing author-review DOCX/PDF are not certified exports from a journal-provided file.
- [ ] **Final rendering:** the journal's current Word template download link was identified on the official guidelines page but the file download endpoint was inaccessible in this environment. Obtain the current DOCX/LaTeX template locally, export the complete manuscript into it, and inspect every page, references, hyperlinks, metadata, page breaks and supplementary material. The Markdown source remains the editable canonical draft.
- [ ] **Author rights sign-off:** author confirms ownership/permission for project-authored source and manuscript text, fixture attribution, logo provenance and any remaining third-party material. The current rights review is technical/provenance evidence, not legal advice or legal clearance.
- [ ] **Reviewer clearance:** author checks each candidate for recent collaboration, shared grants, supervision, institutional/personal conflicts, editorial roles and JORS eligibility; then selects the final five. Public profile/contact details do not prove independence or willingness.
- [ ] **Author final approval:** author approves the final manuscript, author details, cover letter, declarations, reviewer suggestions and APC/waiver choice.
- [ ] **Submission authorization:** explicit author authorization is required before the manuscript is submitted. No submission has been made.

## Test and reproducibility evidence

The immutable release commit `7451ef55952a44852fda24bd7cc43568948c7b7f` passed its Engine CI and independent clean-runner reproduction checks. Earlier JORS branch heads also passed:
- Commit `fb45f7ed726bf65021190c85f44bcfd1ed6e6e35`: Engine CI run [47334595374](https://github.com/AssayFlux/Molecularis/actions/runs/47334595374), 14/14 jobs; independent reproduction [47334595359](https://github.com/AssayFlux/Molecularis/actions/runs/47334595359).
- Commit `4e9d0b23fa578fef8e85001d553ece91e82634a2`: Engine CI [47347960752](https://github.com/AssayFlux/Molecularis/actions/runs/47347960752), 14/14 jobs; independent reproduction [47347960733](https://github.com/AssayFlux/Molecularis/actions/runs/47347960733).

A fresh verification pair must be attached to the final documentation branch head after the last JORS-only edits. The earlier exact-head pair on `4064f42f1c95bb7c9f5a38f8a47b0e80e47f84d1` passed: Engine CI run [47363954506](https://github.com/AssayFlux/Molecularis/actions/runs/47363954506), 14/14 jobs; independent Ubuntu 24.04 / Python 3.12 reproduction run [47363954305](https://github.com/AssayFlux/Molecularis/actions/runs/47363954305). Engineering CI does not establish scientific validity.

## JORS-specific requirements assessment

| Requirement | Assessment |
|---|---|
| Substantive research software contribution | Described in manuscript; editorial judgement remains with JORS |
| Public source repository and open licence | GitHub repository and Apache-2.0 identified |
| Public archive with persistent identifier | DOI author-confirmed; deposited-file identity/checksum unresolved |
| Installation and versioning | PyPI 0.1.0 published; independent post-publication install smoke test recommended |
| JORS Software Metapaper structure | Drafted against the supplied template text and current JORS guidance |
| Citation/reference style | Vancouver numbered references with parenthetical numeric citations, following current JORS author guidelines |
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
