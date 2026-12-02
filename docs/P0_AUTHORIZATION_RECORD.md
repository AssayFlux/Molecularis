# P0 Project-Authority Authorization Record

**Recorded:** 2026-12-02  
**Repository:** `AssayFlux/Molecularis`  
**Branch at authorization:** `CORE`  
**Authority basis:** self-attestation in the Molecularis project conversation; identity and institutional role not independently verified.

## Authorization statement

The project user stated: “Yes I am the authority, authorising you to complete p0”.

## Scope authorized

- Continue P0 repository engineering and implementation.
- Update P0 plans, acceptance evidence and risk registers accurately.
- Add and run automated tests and CI checks where available.
- Prepare deployment validation instructions and institutional review materials.
- Preserve fail-closed behavior until each required control is evidenced.

## Boundaries

This conversational authorization is not a cryptographic signature or proof of institutional appointment. It does not by itself:

- grant rights to train on any dataset or override dataset license, consent, privacy, ethics, export-control or contractual restrictions;
- establish institutional identity-provider configuration, role mapping, signing-key custody, revocation or verifier operation;
- configure or validate university host isolation, network egress, OCI runtime, quotas, off-host backup or recovery objectives;
- substitute for independent security, privacy, scientific or system-owner review where required;
- certify target hardware or authorize actual model training.

Unknown data classification remains Restricted. Until the relevant evidence exists, use synthetic or explicitly public data only and do not run unreviewed generated code in-process.

## Current decision

**Engineering work: AUTHORIZED TO PROCEED.**  
**P0 acceptance: OPEN / NOT PASSED.**  
**Restricted-data use and real model training: NOT AUTHORIZED BY THIS RECORD.**

## Evidence needed to close remaining gates

1. Target-host rootless Docker/Podman isolation and quota test report.
2. Approved OCI image publisher/digest and signature-verification policy.
3. Host/network-level egress allowlist and adversarial DNS/proxy-bypass tests.
4. End-to-end multi-service provenance, replay, invalidation, cancellation and failure tests.
5. Expanded crash/corruption matrix and institution-controlled encrypted/signed off-host backup/restore drill with RPO/RTO.
6. OS/native vulnerability, binary provenance/hash and license-obligation review.
7. Dataset-by-dataset provenance, terms, privacy/ethics and explicit training-permission records.
8. Configured identity provider, role mapping, signing-key custody and approval-verifier evidence.
9. Required independent review and recorded acceptance by the responsible security/privacy/system owners.

This record intentionally preserves the distinction between authorization to do engineering work and evidence that the platform is safe and approved to operate.
