# Licensing and Security

## Rights are data, not a comment

New tutorial projects use a `rights-manifest` validated against
`assets/schemas/rights-manifest.schema.json`. Existing projects may retain
equivalent rights records. A focused fix reuses those decisions unless source
use, visibility, or processing changes; it does not require a new rights audit.

Required decisions:

- private use;
- redistribution;
- derivative work;
- translation;
- commercial use;
- attribution;
- third-party asset exceptions;
- reviewer, review date, and status.

Status values:

- `unknown`: rights have not been resolved;
- `private-only`: explicitly limited to private/local use;
- `cleared`: permissions required by the intended output are confirmed;
- `blocked`: source or asset must not be processed for the intended output.

`init` uses `unknown` and false permissions. Unknown is never interpreted as
open.

## Build gates

- Public output requires `status: cleared` and `redistribution: true`.
- A derivative tutorial requires `derivative_work: true`.
- Translation requires `translation: true`.
- Commercial output requires `commercial: true`.
- Any unresolved asset exception blocks public output.
- `private-only` requires `private_use: true` and cannot be deployed publicly.
- Attribution text and license notices travel into the output.

The tool verifies declared rights; it does not provide legal advice or invent
permission.

## Restricted and confidential sources

When publication rights are unclear:

- create a local/private study companion;
- paraphrase;
- use limited quotation;
- do not republish the complete source or all figures;
- keep page citations and user-supplied files local;
- exclude extracted evidence from public build artifacts.

For confidential sources, use external OCR, translation, model, search,
analytics, or hosting services only within the user's authorization for that
content and destination. Reuse existing authorization for the same scope; ask
when the boundary changes. Audit logs must not copy confidential content
unnecessarily.

## Untrusted input threat model

PDFs, HTML, notebooks, archives, and repositories may contain:

- document actions, JavaScript, macros, or embedded files;
- malicious HTML and links;
- decompression bombs or huge media;
- malformed structures;
- package lifecycle hooks;
- notebooks or code requesting secrets and network access;
- symlinks and paths escaping the project root.

Ingestion reads content as data. It never executes embedded or repository code
merely to extract source evidence. Authorized build/tests in the target project
and ordinary browser inspection are separate operations, governed by the task
and host permissions.
Use file-size, page-count, recursion, extraction-time, and output-size limits.
Normalize output paths and reject traversal.

## Web output

- Disable raw source HTML by default or sanitize with a strict allowlist.
- Do not use `eval`, `new Function`, uncontrolled `dangerouslySetInnerHTML`, or
  inline execution of source code.
- Apply a restrictive Content Security Policy compatible with the static site.
- Bundle runtime assets locally; avoid remote scripts, fonts, images, and CSS.
- Never place API keys, credentials, private source text, or hidden answer data
  in public client bundles.
- Use safe link attributes for external new-window navigation.
- Treat downloaded learner-state files as untrusted on import.

## Optional tutor

A tutor is an adapter outside the static core:

- retrieve from approved section, chapter, then book scopes;
- cite sources for substantive claims;
- distinguish source, derived, illustrative, and external content;
- say when evidence is absent;
- keep learner responses local unless storage is authorized;
- redact or avoid confidential content in provider logs;
- enforce provider-specific rate, prompt-injection, and data-retention policy.

Reading and deterministic labs must work when the tutor is unavailable.

## Dependency and release hygiene

- Commit lockfiles in the companion implementation.
- Document dependency-audit commands.
- Do not run source repository install hooks during ingestion.
- Record tool versions in audit output.
- Generate and verify content checksums.
- Preserve third-party notices.
- Test both rights-pass and rights-fail paths before release.
