# JORS Submission Readiness

**Target:** Journal of Open Research Software (JORS), Software Metapaper  
**Preparation branch:** `Publication/Journal/JORS/001`  
**Software version described:** 0.1.0  
**Software DOI:** https://doi.org/10.5281/zenodo.24818428  
**Status:** Manuscript and branch verification preparation; not submitted.

## Completed in this branch

- [x] Dedicated JORS branch created from the isolated journal-preparation branch.
- [x] JORS-specific manuscript drafted using the journal's Software Metapaper structure (Overview, Availability, Reuse Potential).
- [x] Software DOI, GitHub release and Apache-2.0 license included.
- [x] Scientific claims bounded to implementation and engineering evidence; no broad biological, clinical or security validation claimed.
- [x] CI workflow push and pull-request filters extended to this JORS branch.
- [x] Independent reproducibility workflow push and pull-request filters extended to this JORS branch.
- [x] Cover-letter draft and final-submission checklist prepared.

## Must pass before submission

- [x] Confirm the JORS preparation commit `3f9f8cc1a783747b3fac0bfed98d62d8c27717e6` passed Engine CI: run 1098 (`47314489923`), 14/14 jobs successful.
- [x] Confirm the same preparation commit passed independent clean-runner reproduction: run 156 (`47314490091`), Ubuntu 24.04 / Python 3.12 successful.
- [ ] Await and verify Engine CI and independent reproduction for the current JORS manuscript/reviewer-candidate commit `b8747fee9b22bb0b7861a21b196406932a66682d` (Engine run `47318452302`; reproduction run `47318451757`; both were pending at last check). Earlier release-pinned Engine CI and clean-runner reproduction passed on `7451ef55952a44852fda24bd7cc43568948c7b7f`.
- [x] Align the manuscript's main sections and Availability metadata fields with the JORS Software Metapaper structure (Overview, Availability, Reuse Potential; archive and code-repository metadata, author roles, abstract, quality control, funding and competing-interest sections). The abstract was reduced to approximately 100 words and the comparison with specialist software clarified.
- [x] Generate an editable DOCX draft and PDF proof copy from the current manuscript; both files were checked for successful creation and PDF text extraction.
- [ ] Rebuild and visually inspect the submission file using the journal's exact downloadable Word or LaTeX template. The legacy DOCX template download was inaccessible during this preparation, so the generated files use a clean A4 journal-style layout and are not represented as exact official-template output.
- [ ] Confirm the journal submission metadata and software archive agree on author affiliation. The currently published software metadata records **Independent Researcher**; the manuscript draft uses **AssayFlux, India** to reflect the author's stated preference. The Zenodo record metadata must be edited by its owner if the affiliation is to be changed; do not imply it has already changed.
- [ ] Confirm the corresponding-author email address.
- [x] Add explicit funding and competing-interest declaration sections to the manuscript.
- [ ] Author confirms the actual funding statement (including any external support) and competing-interest declaration; the APC-waiver request is separate from research funding.
- [x] Research five provisional reviewer candidates and record expertise, current publicly listed institutional contact details and profile sources in `JORS_REVIEWER_CANDIDATES.md`; email/affiliation corrections were checked against current institutional or research-software community pages.
- [ ] Author verifies no conflicts of interest, confirms journal eligibility, and selects the final five. Public contact details do not establish independence or availability.
- [x] Inspect the Apache-2.0 project licence, `pyproject.toml`, `THIRD_PARTY_NOTICES.md`, optional dependency groups and identified fixture provenance. The technical inventory is documented; it explicitly does not claim legal clearance.
- [ ] Complete exact-version third-party licence/notice review and author confirmation for all reused fixtures, datasets, bundled components and manuscript material. No figures are currently included.
- [x] Draft a request for a full APC waiver in the cover letter, based on the author's stated inability to pay. This is a request only; the journal must approve it before publication can be treated as fee-free.
- [ ] Author approves the final manuscript, author details, reviewer suggestions, cover letter and fee/waiver choice.

## Journal requirements checked

The official JORS instructions state that Software Metapapers describe publicly available research software, require a public repository deposit under an open license and a persistent identifier, and use the journal's software-paper template. The submission checklist asks for five potential reviewers, a cover letter, author permission, and agreement to APC terms; waiver requests must be made at submission. References use Vancouver numeric style.

Official instructions: https://openresearchsoftware.metajnl.com/about/submissions

## Branch-difference audit

A comparison of `Publication/Journal/JORS/001` against `Software-v0.1.0` shows the JORS branch is ahead and has no commits behind. The file-level diff is limited to CI workflow filters, citation metadata, README/JOSS audit material and JORS preparation documents; no Python source files or runtime implementation files were changed in this journal-preparation branch.

## Scope and claim controls

- A passing test or synthetic demonstration is engineering evidence, not scientific validation.
- The fourteen service areas must not be described as fourteen independently validated scientific tools.
- The software DOI identifies version 0.1.0, not a journal article.
- The article is a software metapaper and does not claim new empirical research results.
- Do not claim the paper is submitted, accepted or peer reviewed until the journal confirms those states.
- The journal branch is intentionally isolated. Do not merge it into CORE or the Zenodo publication branch without explicit approval.

## Final submission handoff

After all gates pass, the author must log in to the JORS submission portal, upload the final manuscript and any figure/source files, enter five reviewer suggestions, include the cover letter, complete declarations, and submit. Any APC/waiver agreement is an author decision and must not be made by an assistant.
