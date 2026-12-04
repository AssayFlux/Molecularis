# JOSS eligibility audit — Molecularis

**Audit date:** 2026-12-04  
**Audited branch:** `Publication/Journal/JOSS/001`  
**Audited branch HEAD at audit start:** `0b29ffccfa02951e0873947fe85ce55b0126a28d`  
**Repository:** https://github.com/AssayFlux/Molecularis  
**Purpose:** Stage 1 eligibility and repository-practice screening before manuscript preparation.

> **Decision: NOT ELIGIBLE TO SUBMIT YET.** The public-development-history gate is not met on the evidence currently available. Research-use evidence also remains to be assembled and verified. This is a readiness audit, not a JOSS editorial decision or a prediction of acceptance.

## 1. Executive result

| JOSS screening area | Audit result | Evidence / action |
|---|---|---|
| Public development history exceeding six months | **BLOCKED — not met** | Molecularis repository created 2026-11-20; its predecessor repository, AssayFlux/Kinetics, was created 2026-11-05. Neither date is six months before this audit. |
| Sustained development distributed over six months | **BLOCKED — not met** | The visible Molecularis and Kinetics activity is concentrated in November–December 2026. A large number of commits/PRs in this short period does not replace elapsed public development time. |
| Open development | **PARTIAL** | Both repositories are public now and accept issues/PRs. The exact date each repository first became public is not exposed by the repository metadata inspected; creation date alone does not prove public visibility from that date. |
| Research impact / demonstrated research use | **NOT ESTABLISHED** | No external adoption, research-group use, or scholarly publication using Molecularis was identified in the repository evidence inspected. Developer demonstrations are described in project records but require a separate evidence dossier and clean reproduction. |
| OSI-approved license | **PASS** | A complete Apache-2.0 LICENSE file is present. |
| Major author contribution | **SUPPORTED, verify at submission** | Commit/PR history identifies Md Safarujjaman / AssayFlux as the principal and currently visible contributor. Final author and contribution statement remains the author's responsibility. |
| Packaging and installation | **PASS — preliminary** | Python package metadata exists in `pyproject.toml`; core package has a CLI entry point and Python >=3.10 declaration. Reviewer installation must still be tested on the frozen JOSS commit. |
| Documentation and community pathways | **PARTIAL / promising** | README, CONTRIBUTING.md and SECURITY.md exist. Public issues and pull requests are enabled. No external contributor or external issue discussion was found in the inspected records. |
| Automated tests and CI | **PARTIAL** | CI workflows and tests exist, but their branch filters do not include `Publication/Journal/JOSS/001`; no CI run on this JOSS branch was found at audit time. |
| Release process | **PARTIAL / PASS for current software release** | Molecularis 0.1.0 has a published GitHub release and Zenodo DOI. The predecessor Kinetics repository had no GitHub releases in the API response inspected. |
| JOSS paper | **NOT PRESENT** | No `paper.md` exists at the audited JOSS branch HEAD. This is a submission-package task for a later stage. |

## 2. Repository identity and public-history evidence

### Molecularis repository

GitHub repository metadata returned:

- Repository: `AssayFlux/Molecularis`
- Created: `2026-11-20T17:27:40Z`
- Current visibility: public
- Default branch: `CORE`
- Issues enabled: yes
- Pull requests enabled: yes
- Archived: no
- Repository URL: https://github.com/AssayFlux/Molecularis

The repository's current public commit history inspected through the GitHub API is concentrated in late November and early December 2026. The first 300 commits returned across the inspected pages span approximately 2026-11-26 through 2026-12-04; this is not evidence of six months of activity.

The Molecularis pull-request list inspected contained PRs #1–#30. The visible PR author for these records was `AssayFlux`; no outside contributor was identified in that list. The inspected Molecularis issues endpoint contained no non-PR issues. The existence of PRs is positive evidence of a review/change workflow, but self-authored PRs do not establish external collaboration.

### Kinetics predecessor

The predecessor repository is verifiable:

- Repository: https://github.com/AssayFlux/Kinetics
- Created: `2026-11-05T07:08:33Z`
- Current visibility: public
- Default branch: `main`
- Latest recorded push in repository metadata: `2026-11-20T16:59:07Z`

The Molecularis identity migration is documented by Molecularis PR #1, “Complete Kinetics → Molecularis identity migration,” merged on 2026-11-21. The PR's base commit `25925f0432fe9b0a950f8bbdd6827881854176b3` is fetchable from `AssayFlux/Kinetics`, which supports continuity of source history between the two repository identities.

The Kinetics repository's inspected pull-request list contained PRs #1–#78, with visible PR authorship attributed to `AssayFlux`. One Kinetics issue (#69) was visible in the inspected issue endpoint. The Kinetics releases endpoint returned no releases; the tags reference endpoint did not return a tag collection.

**Important limitation:** GitHub's repository `created_at` field is not itself proof of the exact date on which a repository became public. The audit confirms creation dates and currently public access, but does not establish an archived visibility-change date. The owner should preserve any contemporaneous public evidence if it exists. Do not claim that either repository was public from inception without supporting evidence.

### Six-month timing

As of 2026-12-04, neither the Molecularis repository nor its Kinetics predecessor has six months of established history.

If JOSS accepts the Kinetics repository as a continuous predecessor and evidence establishes that it was public from its creation on 2026-11-05, the earliest six-calendar-month point would be 2027-05-05 at 07:08:33 UTC. Because the JOSS screening language requires more than six months, a conservative earliest date on that assumption is **2027-05-06**.

If JOSS evaluates only the Molecularis repository's own public history, the corresponding six-calendar-month point from its creation timestamp is 2027-05-20 at 17:27:40 UTC; a conservative earliest date would be **2027-05-21**.

These are date calculations, **not guarantees of eligibility**. JOSS must be satisfied that the predecessor is genuinely the same continuing software project and that its development was public. The current evidence is insufficient to promise that predecessor history will be accepted.

## 3. Open-source and repository access

### Positive evidence

- Repository is currently public and not archived.
- Issues are enabled.
- Pull-request creation is enabled for all users.
- An Apache License 2.0 text file is present.
- `README.md`, `CONTRIBUTING.md`, and `SECURITY.md` are present.
- Python packaging metadata is present in `pyproject.toml`.
- Automated tests and GitHub Actions workflows are present.
- Molecularis 0.1.0 GitHub release is published at https://github.com/AssayFlux/Molecularis/releases/tag/Software-v0.1.0.
- The software citation metadata includes DOI `10.5281/zenodo.24818428`.

### Gaps and cautions

- Public availability from inception is not proven by the creation timestamp alone.
- The visible PR activity is concentrated in a short period and is predominantly from one account.
- No external contributor or outside research-group adoption was identified in the inspected public records.
- GitHub Discussions are disabled. This is not by itself a JOSS blocker because issues and PRs are enabled, but a clear public support route should be documented.
- The JOSS branch is not protected. This is a repository-governance improvement, not a stated JOSS pre-review gate.
- The CI workflows currently trigger on `CORE`, `Publication/Software/001`, and `Software-v*` tags; the JOSS branch is excluded.
- No CI run was found for the JOSS branch at the audited HEAD. Passing CI on the Zenodo publication branch is useful evidence, but is not a substitute for verifying the exact JOSS submission commit.

## 4. Research-use evidence boundary

The repository includes demonstration scripts, tests, benchmarks, scientific reference checks, and engineering audit documents. The previous repository audit records owner-run Sequence and Kinetics demonstrations, while explicitly distinguishing owner-provided evidence from independently reproduced results.

These materials are useful starting points, but they do not by themselves demonstrate external adoption or establish broad scientific validity. A separate Stage 2 dossier must identify the research question, software version/commit, input provenance, method, outputs, reference comparison, environment, limitations, and reproducible evidence. Claims must remain limited to what those records actually show.

No publication or preprint using Molecularis, independent research-group adoption, or external contributor activity was identified in the records inspected for this Stage 1 audit. This is a statement about the evidence inspected, not proof that no such use exists elsewhere.

## 5. CI branch-filter finding

At the audited JOSS branch HEAD, the workflow definitions include:

- `.github/workflows/ci.yml`: push and pull-request branch filters list `CORE` and `Publication/Software/001`; release tags matching `Software-v*` are also included.
- `.github/workflows/independent-reproducibility.yml`: push and pull-request branch filters list `Publication/Software/001`; release tags matching `Software-v*` are also included.
- `.github/workflows/t0-hardware.yml`: a separate manually dispatched / T0-specific workflow.

Therefore the two main test/reproducibility workflows do not automatically run for pushes or pull requests targeting `Publication/Journal/JOSS/001`. This must be corrected and verified in a later JOSS-only change before relying on CI for the paper submission.

## 6. Stage 1 decision and required follow-up

**Stage 1 outcome: COMPLETE — submission eligibility is currently BLOCKED.**

Do not submit Molecularis to JOSS now. Do not attempt to satisfy the history gate by generating artificial commits, backdating commits, rewriting history, or manufacturing external engagement.

Before reconsidering submission:

1. Preserve evidence of the actual public availability date and project continuity for Kinetics → Molecularis.
2. Allow the required public-development period to elapse while making genuine, useful, documented improvements and responding to real feedback.
3. Build the Stage 2 research-use dossier with reproducible developer use and, where possible, independent external use.
4. Establish real community interaction and contributor pathways; do not manufacture issues, users, reviews, or citations.
5. Update the JOSS branch CI filters and obtain passing checks on the exact JOSS branch commit.
6. Complete the later software, paper, reproducibility, and final submission audits.

## 7. Sources inspected

### Official JOSS guidance

- Submission requirements: https://joss.readthedocs.io/en/latest/submitting.html
- Review criteria: https://joss.readthedocs.io/en/latest/review_criteria.html
- Paper format: https://joss.readthedocs.io/en/latest/paper.html

### GitHub records

- Molecularis repository metadata: https://api.github.com/repos/AssayFlux/Molecularis
- Molecularis commits: https://api.github.com/repos/AssayFlux/Molecularis/commits
- Molecularis pull requests: https://api.github.com/repos/AssayFlux/Molecularis/pulls?state=all
- Molecularis releases: https://api.github.com/repos/AssayFlux/Molecularis/releases
- Kinetics predecessor metadata: https://api.github.com/repos/AssayFlux/Kinetics
- Kinetics predecessor pull requests: https://api.github.com/repos/AssayFlux/Kinetics/pulls?state=all
- Molecularis identity migration PR #1: https://github.com/AssayFlux/Molecularis/pull/1
- Molecularis 0.1.0 release: https://github.com/AssayFlux/Molecularis/releases/tag/Software-v0.1.0

**Audit scope limitation:** This audit used repository metadata, visible commit/PR/issue/release records, selected branch files, and current official JOSS documentation. It did not perform a full source-code review, independent scientific validation, a complete GitHub visibility-history investigation, or an external researcher interview.
