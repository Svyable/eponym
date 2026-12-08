# Private Eponym — draft intake and publication specification

Status: proposed interface contract, v1. This document describes a workflow, not a deployed API or database migration. Eponym's public field guide and its private discovery intake are separate surfaces.

## Purpose and trust boundaries

A researcher can prepare a theorem candidate in ChatGPT or another external research environment, import it into an authenticated private Eponym workspace, and preserve its statement, proof, provenance and verification evidence before deciding whether to publish. A private draft is not an accepted discovery, an independently verified theorem, a priority claim or a registered eponym.

This repository is public. Never commit private draft payloads, titles, statements, proof files, checksums of confidential evidence, credentials, or private record identifiers here, even on a branch or pull request. Store actual drafts and artifacts in owner-authorized private storage. No public page, search index, analytics event, build log or public API may disclose private material.

## Markdown spread

A private candidate's Markdown view should present the following sections, with links to private evidence authorized for the current viewer:

1. **Identity:** working title, subtitle, discipline, proposed honorary name (optional), attribution and AI-assistance disclosure.
2. **Exact statement:** LaTeX, quantifiers, definitions, hypotheses and scope; distinguish theorem candidates, proved claims, conjectures and corollaries.
3. **Plain-language significance:** what the result changes; comparison with the previous bound or baseline; what it does not settle.
4. **Proof:** complete argument or explicit outline, numbered lemmas, dependency graph, proof gaps and counterexample attempts.
5. **Evidence:** exact computations and their parameter ranges, reproducible commands, code and proof artifacts, SHA-256 digests, pinned toolchain/dependencies, immutable source references and CI/replay logs where available.
6. **Review:** separate statuses for written proof, computational checks, formal kernel replay, independent proof audit, novelty, significance and naming collision. A finite check is not a universal proof.
7. **Prior art and attribution:** authoritative references with stable links, clear distinction between classical inputs and proposed new contributions; no unearned priority.
8. **Version history and open work:** predecessor/supersession links, correction log, unresolved claims and next tests.
9. **Release controls:** private by default; explicit publication authorization, publication eligibility, and payment state (if applicable) recorded independently.

## Interchange format

The provisional JSON version is `eponym-external-theorem-draft-v1`. Markdown is the human-readable view; JSON carries structured state. Suggested fields:

| Field | Meaning |
| --- | --- |
| schema_version | Versioned interchange contract |
| title, subtitle, discipline | Research identity |
| proposed_eponym, honorary_namesake | Optional proposed names, not historical priority |
| attribution_note | Attribution and assistance disclosure |
| visibility, status, submission_kind | Private draft by default; distinguishes formalized and unformalized candidates |
| statement_latex, definitions, assumptions, plain_language | Exact statement and interpretation |
| strengthening, proof_outline | Optional additional claims and proof structure |
| evidence or formal_evidence | Artifact names, SHA-256 digests, verification status, formal replay status and pinned references |
| prior_art | Bibliographic records and URLs |
| novelty_status, name_collision_status, significance_review_status | Independent review dimensions |
| publication_eligible, publication_authorized, payment_collected | Separate flags, default false |
| cloud_record_created | Server-confirmed record creation only; never inferred from a local export |

Accept historical draft field variants via explicit normalization; reject unknown schema versions rather than guessing. Preserve original input and immutable revisions; do not silently convert a claim to a stronger one. Owner identity, publication flags and verification outcomes are server-controlled: importing a JSON file must not grant access or mark a proof verified or published.

## Intake and review workflow

- Export a local private draft package (JSON, Markdown proof, optional executable verifier, evidence manifest).
- Authenticate the actual Eponym account and resolve its owner/workspace; on mismatch or missing profile, stop without database writes. A connector identity alone is not proof of application ownership.
- Validate the schema, size limits and artifact digests; store private artifacts and create an owner-scoped draft with idempotent revision identity. Return the real record ID and status only after successful persistence.
- Run verification in an isolated environment, without secrets or untrusted network access by default. Record commands, revisions, toolchains, exit codes and logs. Distinguish author-reported from independently replayed checks and formal proof from bounded computation.
- Review exact proof, originality, naming and significance separately. Failed checks or unresolved gaps remain visible privately; corrections create new revisions rather than erasing history.
- Only an authorized owner may explicitly release a selected revision after eligibility gates are satisfied. Never publish automatically on import, proof replay, payment or a suggested name. Public export is a deliberate sanitized snapshot, not a live private record.

## Acceptance tests for a future implementation

- An unauthenticated or different-owner request cannot list, fetch, modify or download a draft or its evidence.
- Missing/mismatched identity fails closed; retrying an identical authorized import does not duplicate a revision.
- Tampered artifacts and unknown schema versions are rejected; author-reported checks cannot set independently verified status.
- Private content cannot appear in the public field guide, public search, logs, previews, or Git history.
- A draft with an open proof gap or unfulfilled release gates cannot be published; payment does not imply authorization.
- A selected published revision contains only explicitly approved material, with attribution and verification limitations intact.
- A new revision retains provenance and predecessor relationships; an unapproved newer version remains private.

The public [field guide](README.md) remains a catalog of reusable proof moves, not a private discovery register. Implementation and security tests are future work; no production endpoint or formal verification is represented by this specification.
