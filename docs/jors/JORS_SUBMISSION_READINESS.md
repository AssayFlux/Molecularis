# JORS Submission Readiness

**Target:** Journal of Open Research Software (JORS), Software Metapaper  
**Preparation branch:** `Publication/Journal/JORS/001`  
**Software version described:** 0.1.0  
**Zenodo status:** deposit metadata and exact release-archive checksum prepared; no public Zenodo DOI is asserted.  
**Status:** Checklist reassessed after the PyPI publication workflow completed on 4 December 2026. PyPI version `Molecularis` 0.1.0 was built, validated and uploaded successfully through GitHub Actions run [47332381396](https://github.com/AssayFlux/Molecularis/actions/runs/47332381396). Both the wheel and source distribution received HTTP 200 OK responses from PyPI; the publish job also generated a PyPI publishing attestation. The immutable `Software-v0.1.0` GitHub release is unchanged. The manuscript and readiness documents reflect PyPI availability. The prior provisional DOI could not be verified and has been removed from the manuscript and citation metadata. The exact release ZIP, proposed metadata and expected SHA-256 are prepared in ZENODO_DEPOSIT.md and ZENODO_DEPOSIT_METADATA.json. Publishing still requires the author's authenticated Zenodo account, and the final public DOI/checksum must be verified. Remaining gates: confirm the public Zenodo record and exact archive, obtain and export using the current official JORS template, obtain author sign-off on the documented third-party rights review, author reviewer conflict/eligibility checks, final author review/approval, and explicit submission authorization. Not submitted.

## Completed in this branch

- [x] Dedicated JORS branch created from the isolated journal-preparation branch.
- [x] JORS-specific manuscript drafted using the journal's Software Metapaper structure (Overview, Availability, Reuse Potential).
- [x] GitHub release and Apache-2.0 project licence identified. Zenodo metadata prepared separately; no unverified DOI is claimed.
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
- [x] Verify the previous JORS branch head `fb45f7ed726bf65021190c85f44bcfd1ed6e6e35`: Engine CI run `47334595374` completed successfully with 14/14 jobs passing; independent Ubuntu 24.04 / Python 3.12 reproduction run `47334595359` completed successfully.
- [x] Verify the JORS preparation content and aligned package metadata on commit `4e9d0b23fa578fef8e85001d553ece91e82634a2`: Engine CI run `47347960752` passed all 14 jobs, including package build, Python 3.10/3.11/3.12 compatibility, optional scientific profiles and Node worker contracts; independent Ubuntu 24.04 / Python 3.12 reproduction run `47347960733` passed. The only later change in this commit sequence is this readiness/README evidence update; no runtime, packaging, manuscript or test files changed after those successful checks.
- [x] Generate author-review DOCX and PDF proofs on 4 December 2026; these are JORS-structure proofs, not verified exports from the current official template. The proof files were handed off in this conversation and are not committed to the branch.\n- [ ] Obtain the current official JORS template, convert the manuscript from it, and visually inspect the final DOCX/PDF. A prior checklist entry had recorded A4 proof copies, but no verified export from the current official template is available.
- [ ] Publish the prepared Zenodo deposit using the authenticated author account; confirm the public record metadata and compare the downloaded deposited file's SHA-256 with `c1addb2f477b4e43a3a5bf5bf96a38520fbb585a1c8551c43a4a72969c4b6c34`. No authenticated Zenodo integration is available in this session; see `ZENODO_DEPOSIT.md`.
- [ ] Obtain the current official JORS Word/LaTeX template, rebuild the submission file from it, and visually inspect the complete rendered output. The previous DOCX/PDF are clean A4 proof copies, not verified official-template exports. The official submissions page is intermittently inaccessible to the current retrieval environment, and the legacy Word-template download endpoint also failed; do not mark this item complete until the actual template file is obtained and checked.
- [x] Author confirmed **Independent Researcher** as the intended affiliation; manuscript and cover letter now use this affiliation. Zenodo record metadata and archive identity have not been independently verified in this audit; complete the archive check below before submission.
- [x] Corresponding-author email supplied: `assayflux@gmail.com`.
- [x] Add explicit funding and competing-interest declaration sections to the manuscript.
- [x] Author confirms no external funding for Molecularis development or manuscript preparation.
- [x] Author confirms no competing interests.
- [x] Research five provisional reviewer candidates and record expertise, current publicly listed institutional contact details and profile sources in `JORS_REVIEWER_CANDIDATES.md`; email/affiliation corrections were checked against current institutional or research-software community pages.
- [ ] Author verifies no conflicts of interest, confirms journal eligibility, and selects the final five. Public contact details do not establish independence or availability.
- [x] Inspect the Apache-2.0 project licence, `pyproject.toml`, `THIRD_PARTY_NOTICES.md`, optional dependency groups and identified fixture provenance. A JORS-specific assessment is recorded in `JORS_RIGHTS_REVIEW.md`; it explicitly does not claim legal clearance.
- [x] Complete the technical/provenance review and record findings in `JORS_RIGHTS_REVIEW.md`; no blanket legal clearance is claimed.\n- [ ] Author signs off on ownership, fixture attribution and any remaining trademark/permission questions; inspect exact optional-package native notices if those dependencies are bundled or redistributed. No figures are currently included.
- [x] Draft a request for a full APC waiver in the cover letter, based on the author's stated inability to pay. This is a request only; the journal must approve it before publication can be treated as fee-free.
- [ ] Author approves the final manuscript, author details, reviewer suggestions, cover letter and fee/waiver choice.
- [x] Author confirms the manuscript is original and has not been published or submitted to another journal; the software release is published on GitHub and PyPI; the Zenodo deposit is pending. The author must reconfirm the portal declaration at submission.
- [ ] Author gives final permission to submit the manuscript and confirms all author/contributor attribution and all included material are accurate.
- [ ] Author confirms the final five reviewer suggestions are independent, eligible and conflict-free under current JORS policy.
- [x] Author accepts the journal's APC payment obligation if the manuscript is accepted and a waiver is not granted. A full-waiver request may still be made, but is not an approval or guarantee; confirm the final amount and payment terms in the journal portal before final submission.

## Official JORS submission checklist — item-by-item assessment

This section records the checklist text supplied by the author on 4 December 2026. A tick means there is evidence in the repository or release; it does not mean the journal has accepted the item.

| JORS requirement | Current assessment | Evidence / remaining action |
|---|---|---|
| Code is a substantive intellectual contribution | **Editorial decision** | Manuscript describes typed service contracts, capability registry, Rulebook-governed execution and provenance-bearing artifacts. Substantiveness is for JORS editors to assess; do not mark as guaranteed. |
| Easy installation and versioning; preferably package registry | **Completed for PyPI** | PyPI version `Molecularis` 0.1.0 was uploaded successfully by the trusted-publishing workflow. Wheel and sdist upload responses were HTTP 200 OK; PyPI attestation was generated. Install with `python -m pip install Molecularis==0.1.0`. PyPI project: https://pypi.org/project/Molecularis/0.1.0/. Conda availability is not claimed. |
| Conforms to article template; DOCX acceptable | **Not yet verified** | Current Markdown and earlier A4 proof are not an export from the current official template. Obtain the template, convert, and inspect the DOCX/PDF before submission. |
| Original, not previously published or under consideration elsewhere | **Author confirmed** | Author states the manuscript is original; the software release is published on GitHub and PyPI, while the Zenodo deposit remains pending. Cover letter declaration updated; author must still verify the portal statement at submission. |
| Tables/figures referenced; tables in text; figure files supplementary | **No figures or tables currently included** | Manuscript currently contains neither a numbered table nor a figure. No supplementary figure upload is therefore indicated. If any are added, cite each in the body and follow placement/file rules. |
| Figure resolution and file size/format | **Not applicable at present** | No figure files are included. Any later figure must be at least 150 dpi (300 dpi preferred), no more than 20 MB, and in an accepted format; retain the original editable source. |
| Author Guidelines style and bibliography | **Partially met** | The official current JORS guidelines specify Vancouver numbered citations, not Harvard style. In-text citations and bibliography have been revised to Vancouver form; final rendered formatting still needs comparison against the official Word/LaTeX template. |
| Competing interests declared | **Completed, subject to author reconfirmation** | Manuscript states no competing interests, as previously confirmed by the author. |
| URLs for references where relevant | **Completed in draft** | References include DOI URLs. Check final rendered hyperlinks during template proofing. |
| Five potential peer reviewers in Comments for the Editor | **Candidates prepared; author clearance outstanding** | Five names and institutional email addresses are recorded in docs/jors/JORS_REVIEWER_CANDIDATES.md. Author must verify eligibility and conflicts, then enter the final five in the portal's Comments for the Editor field. |
| Cover letter in Comments to the Editor | **Draft prepared; portal placement outstanding** | docs/jors/JORS_COVER_LETTER.md is drafted. It must be pasted/uploaded in the portal's Comments to the Editor area as the system requires; the originality placeholder must first be resolved. |
| All authors gave permission and meet authorship guidelines | **Author confirmation required** | One author is listed. The author must confirm the author/contributor attribution and permission statement at submission. |
| Agree to APC payment terms; waiver request at submission | **Author accepted obligation** | Author explicitly accepts APC payment obligations if accepted and a waiver is not granted. A full-waiver request can still be submitted, but remains subject to written journal approval. Confirm the actual fee and payment terms in the portal before final submission. |

### Release and package-installation status

The JORS branch's `pyproject.toml` has been aligned with the published `PyPI-v0.1.0` package metadata (`name = "Molecularis"`, README long-description metadata, and version `0.1.0`). Comparing `Software-v0.1.0` with `Publication/Software/002` shows three packaging commits ahead and only `pyproject.toml` changed; no Python source/runtime files changed between those refs. The JORS branch now uses the same package metadata as the PyPI release branch.

The PyPI registry release is complete. GitHub Actions run [47332381396](https://github.com/AssayFlux/Molecularis/actions/runs/47332381396) built the wheel and source distribution, passed strict package validation, and uploaded both artifacts with HTTP 200 OK responses through Trusted Publishing. The PyPI project is https://pypi.org/project/Molecularis/0.1.0/ and the version-pinned installation command is:

```bash
python -m pip install Molecularis==0.1.0
```

The workflow logs verify upload, not an independent clean-environment `pip install` performed after publication. That separate installation smoke test remains recommended before submission. Conda availability is not claimed. The immutable Zenodo and `Software-v0.1.0` release artifacts were not modified.

### Article category and research-claim boundary

This submission is prepared as a **JORS peer-reviewed Software Metapaper**. JORS describes Software Metapapers as peer-reviewed articles about reusable research software; it also publishes full-length research papers on creating, maintaining and evaluating research software. The current manuscript documents software architecture, availability, quality-control evidence and reuse potential. It does not report a new empirical scientific study. Recasting it as a conventional full-length research paper would require a defined research question, defensible methods, results, comparison data and analysis that are not established by the current manuscript. Do not invent or infer those results.

## Journal requirements checked

The JORS Software Metapaper structure has been cross-checked against the current official submission guidelines: title and author metadata; an approximately 100-word abstract and keywords; Overview with introduction, implementation/architecture and quality control; Availability with operating system, programming language, system requirements, dependencies, contributors, archive and code repository; Reuse Potential; acknowledgements; funding; competing interests; and references. The template includes an optional emulation-environment field. The current official guidelines explicitly specify Vancouver numerical referencing, with parenthetical in-text numbers and a numbered reference list. The manuscript has been aligned to that requirement; final layout still requires template proofing.

The submission checklist also requires a cover letter, five potential reviewers, author permission, declarations and agreement to APC terms. A waiver request is made to the journal and is not guaranteed. The actual Word/LaTeX template export remains an open formatting gate; the current Markdown and previous proof files are not represented as exact-template output. The earlier third-party template mirror is not authoritative for the current reference style. The current official JORS guidelines specify Vancouver referencing; the manuscript now uses that system. The official DOCX and LaTeX template links are listed on the journal's submission page, but the current DOCX download endpoint was not accessible in this audit. Obtain the template from the journal site and visually inspect the exported manuscript before submission.

Official instructions (checked 4 December 2026): https://openresearchsoftware.metajnl.com/about/submissions. The current page states that Software Metapapers must describe software deposited in a public data repository under an open licence and include the repository persistent identifier. It specifies Vancouver numerical referencing.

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
