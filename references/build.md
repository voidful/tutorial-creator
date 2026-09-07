# Build a Tutorial

Use this reference for a new tutorial or substantive chapter. For a focused edit,
reuse the existing project's representation and inspect only affected contracts.
This flow describes dependencies and completion outcomes, not mandatory approval
stages.

## Establish the brief from available evidence

Identify the requested chapters, audience, prerequisites, source/UI language,
intended visibility, source version, and delivery format. Inspect the relevant
project instructions, routes, ownership boundaries, and build configuration.
Record assumptions alongside the project brief; do not create duplicate
planning documents solely to repeat the same decisions.

Use [product-contract.md](product-contract.md) for deliverables and
[licensing-security.md](licensing-security.md) when source use or visibility
needs review. Reuse recorded permissions. Missing publication rights need not
prevent authorized local inspection or an original structure proposal, but must
remain unresolved for the affected output.

## Ground the content

Prefer authored Markdown, LaTeX, HTML, or original figure/table source over
lossy extraction; use a structured EPUB or tagged PDF before raster crops or
OCR where possible. For PDF equations, figures, tables, code, and reading order,
compare with rendered pages. Preflight inventories the source; it does not
silently run OCR.

Read [source-ingestion.md](source-ingestion.md) for extraction details. Preserve
stable locations and checksums, record conflicts, and avoid guessing missing
symbols or facts.

## Plan learning and representation

For a new tutorial project, use the schemas in `assets/schemas/` and
[tutorial-ir.md](tutorial-ir.md):

| Contract | Content |
| --- | --- |
| Source IR | Immutable evidence, locations, checksums, extraction method, confidence, and review state. |
| Learning IR | Objectives, source-bound claims, examples, misconceptions, retrieval, transfer, and candidate interactions. |
| Interaction IR | One contract per warranted lab: inputs, model, outputs, oracle, feedback, accessibility, and static fallback. |
| Design IR | Learning structure, structural fingerprint, shared tokens, page roles, density, states, and motion. |

There is no Interaction IR file to create when no lab is warranted. For an
existing tutorial, retain its source map and content system unless migration is
part of the request; do not require schema adoption before making a useful fix.
When emitting a bundled IR, satisfy its schema and cross-reference constraints.

Choose a chapter macrostructure with
[learning-structures.md](learning-structures.md). Keep the book's visual system
consistent while allowing different cognitive tasks to produce different
chapter organizations.

Use [pedagogy-and-interactions.md](pedagogy-and-interactions.md) to weigh
interaction value and [interaction-catalog.md](interaction-catalog.md) for a
selected widget's contract. A static worked example is a valid outcome. When a
lab is useful, connect prediction, manipulation, observation, explanation, and
transfer around a single tested model.

## Implement through a representative slice

For a large new build, finish a representative chapter before repeating the
pattern. Include source-bound prose, a worked example, retrieval and transfer,
and a lab only when warranted. Verify model/fallback agreement and the actual
reading experience. Then continue to all requested chapters without treating
the slice as a new approval gate.

Preserve the existing stack when it serves the task. Use
[design-patterns.md](design-patterns.md) for page architecture and
[design-system.md](design-system.md) for shared reading/instrument roles when
these decisions are open. Prefer pre-rendered content, local licensed assets,
and chapter-specific interactive islands. An optional tutor stays outside the
static reading core.

## Finish the requested scope

Use [verification.md](verification.md) to select and run the relevant checks.
For a new tutorial or release, assess [quality-gates.md](quality-gates.md) and
[tutorial-slop-test.md](tutorial-slop-test.md). Record evidence and remaining
issues; do not treat a self-score as proof of learning effectiveness.

Deliver editable source, the requested runnable artifact, build/preview
instructions, coverage, and verification results. If publication was requested
and authorized, complete it within that scope after checks; otherwise report
the prepared artifact's actual state. A local build is not a deployment.
