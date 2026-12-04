# JORS Submission Readiness

**Target:** Journal of Open Research Software (JORS), Software Metapaper  
**Preparation branch:** `Publication/Journal/JORS/001`  
**Software version described:** 0.1.0  
**Software DOI:** https://doi.org/10.5281/zenodo.24818428  
**Status:** Manuscript content and latest JORS-branch CI/reproducibility verified; official-template file export and author-only declarations/approvals remain; not submitted.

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
- [x] Verify latest JORS preparation commit `dcab3dcb888ed9842980489fb74b2cbd221ca222`: Engine CI run `47318530500` completed successfully (14 jobs); independent clean-runner reproduction run `47318530521` completed successfully (Ubuntu 24.04 / Python 3.12).
- [x] Map the manuscript to the JORS Software Metapaper structure: Overview (introduction, implementation and architecture, quality control), Availability (OS, programming language, system requirements, dependencies, contributors, archive and code repository), and Reuse Potential; include acknowledgements, funding, competing interests and references. The abstract is approximately 100 words and the comparison with specialist software is explicit.
- [x] Complete the Availability metadata with tested operating-system scope, Python minimum version, exact optional dependency constraints from `pyproject.toml`, contributor information, archive and code-repository records, publication dates in `dd/mm/yy` format, language and the not-applicable emulation-environment field.
- [x] Update the quality-control paragraph to cite the latest JORS-branch runs: Engine CI run 1123 (`47320852694`, 14/14 jobs successful) and independent Ubuntu 24.04 / Python 3.12 reproduction run 181 (`47320852528`, successful), on preparation commit `e488fb0ce9ea7188a51c209bc63bebd1ddff9974`. The subsequent manuscript/checklist edits are documentation-only and have not yet been tested on a new commit.
- [x] Generate an editable DOCX draft and PDF proof copy from the current manuscript; both files were checked for successful creation and PDF text extraction.
- [ ] Rebuild and visually inspect the submission file using the journal's exact downloadable Word or LaTeX template. The previous DOCX/PDF are clean A4 proof copies, not verified official-template exports. The official submissions page is intermittently inaccessible to the current retrieval environment, and the legacy Word-template download endpoint also failed; do not mark this item complete until the actual template file is obtained and checked.
- [x] Author confirmed **Independent Researcher** as the intended affiliation; manuscript and cover letter now use this affiliation. Verify Zenodo metadata is still consistent before submission; no Zenodo metadata edit is claimed.
- [x] Corresponding-author email supplied: `assayflux@gmail.com`.
- [x] Add explicit funding and competing-interest declaration sections to the manuscript.
- [x] Author confirms no external funding for Molecularis development or manuscript preparation.
- [x] Author confirms no competing interests.
- [x] Research five provisional reviewer candidates and record expertise, current publicly listed institutional contact details and profile sources in `JORS_REVIEWER_CANDIDATES.md`; email/affiliation corrections were checked against current institutional or research-software community pages.
- [ ] Author verifies no conflicts of interest, confirms journal eligibility, and selects the final five. Public contact details do not establish independence or availability.
- [x] Inspect the Apache-2.0 project licence, `pyproject.toml`, `THIRD_PARTY_NOTICES.md`, optional dependency groups and identified fixture provenance. The technical inventory is documented; it explicitly does not claim legal clearance.
- [ ] Complete exact-version third-party licence/notice review and author confirmation for all reused fixtures, datasets, bundled components and manuscript material. No figures are currently included.
- [x] Draft a request for a full APC waiver in the cover letter, based on the author's stated inability to pay. This is a request only; the journal must approve it before publication can be treated as fee-free.
- [ ] Author approves the final manuscript, author details, reviewer suggestions, cover letter and fee/waiver choice.
- [ ] Author confirms the originality / not-under-consideration declaration before submission.
- [ ] Author gives final permission to submit the manuscript and confirms all author/contributor attribution and all included material are accurate.
- [ ] Author confirms the final five reviewer suggestions are independent, eligible and conflict-free under current JORS policy.
- [ ] Author confirms the APC/waiver choice at submission; the drafted full-waiver request is not an approval or guarantee.

## Journal requirements checked

The JORS Software Metapaper template structure has been cross-checked against the journal's published template guidance: title and author metadata; an approximately 100-word abstract and keywords; Overview with introduction, implementation/architecture and quality control; Availability with operating system, programming language, system requirements, dependencies, contributors, archive and code repository; Reuse Potential; acknowledgements; funding; competing interests; and references. The template includes an optional emulation-environment field. The manuscript uses numbered in-text citations; the final bibliography styling must be checked against the actual current template file before submission.

The submission checklist also requires a cover letter, five potential reviewers, author permission, declarations and agreement to APC terms. A waiver request is made to the journal and is not guaranteed. The actual Word/LaTeX template export remains an open formatting gate; the current Markdown and previous proof files are not represented as exact-template output.

Official instructions: https://openresearchsoftware.metajnl.com/about/submissions

Template reference material surfaced during this audit: https://gist.github.com/andreas-h/3bdeccf0c13ee0d2bab7f4898649c4ba (third-party Org-mode mirror describing the journal's LaTeX template) and historical Word-template endpoint: https://s3-eu-west-1.amazonaws.com/ubiquity-partner-network/up/journal/jors/jors_sw_paper_template_0-2.docx. These are reference links, not proof that the currently required template file has been downloaded.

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
