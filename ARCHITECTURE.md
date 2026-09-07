# Architecture

This document describes the companion compiler architecture. Use it when that
toolchain is part of the request. The skill bundle supplies its contracts and
examples; a focused edit to an existing tutorial can use equivalent project
representations without implementing this pipeline.

## Product definition

Tutorial Creator is an evidence-constrained tutorial compiler. It translates
legally usable source material into an auditable learning system; it does not
translate a PDF directly into decorated HTML.

```text
PDF / Markdown / LaTeX / HTML / repository
                  |
          rights and source preflight
                  |
              Source IR
                  |
             Learning IR
                  |
           Interaction IR
                  |
              Design IR
                  |
       static interactive tutorial
                  |
   provenance, model, browser, a11y,
       offline, performance audits
```

Each boundary is persistent and schema-validated. A failure can therefore be
located in extraction, teaching design, model behavior, or presentation instead
of being hidden inside one generation step.

## The four intermediate representations

| IR | Question answered | Authority | Typical artifact |
| --- | --- | --- | --- |
| Source IR | What does the source contain? | Extracted evidence plus review patches | `ir/source.jsonl` |
| Learning IR | What should this audience learn, and in what order? | Source-bound pedagogical plan | `ir/learning.json` |
| Interaction IR | Which executable activity exposes the mechanism? | Deterministic model and learning contract | `ir/interactions/<id>.json` |
| Design IR | Which learning shape and visual system should render consistently? | Learning structure, structural fingerprint, semantic tokens, layouts, states, constraints | `ir/design.json` |

Source IR is append-only evidence. Extraction corrections are patch records, not
silent generative rewrites. Learning IR may paraphrase or add illustrative
examples, but every factual claim records source IDs and epistemic status.
Interaction IR owns the model, tests, fallback, and accessibility contract.
Design IR selects the learning macrostructure before it compiles into semantic
tokens and reusable layout rules. Book-level tokens stay consistent; chapters
may vary structurally when their cognitive tasks differ.

Normative field-level definitions are in the JSON Schemas under
`assets/schemas/`. Human-oriented rules are in
`references/tutorial-ir.md`.

## Source priority and provenance

Use the highest-fidelity legally usable source:

```text
authored Markdown / LaTeX / HTML / notebooks
  > original figures, tables, and diagram sources
  > structured EPUB or tagged PDF
  > embedded PDF text and objects
  > PDF region crops
  > OCR
```

Every source block has a stable ID, source version, page, section path, bounding
box, extraction method, confidence, checksum, and license scope. IDs are based
on stable source coordinates and local sequence, not random UUIDs.

## Generated and authored boundaries

Recommended companion-project boundaries:

- `sources/` and rights manifests are authored inputs.
- `ir/source.jsonl` is generated evidence plus explicit review patches.
- Learning blueprints and approved copy are authored or reviewed.
- `generated/` content and compiled tokens may be rebuilt.
- Chapter MDX outside generated boundaries is never overwritten silently.
- Widget models and tests are authored code; view components consume the model.
- `dist/` is generated output and is never the canonical source.

## Interaction model

A substantial lab follows:

```text
orient -> predict -> manipulate -> observe -> explain -> retrieve -> transfer
```

Formula, numeric result, plot, diagram, and explanation must derive from one
validated domain model. The static fallback uses a checked test vector from that
same model. A widget is rejected when a worked example communicates the idea
equally well at lower complexity.

## Presentation modes

- **Orientation mode**: chapter openers and home pages; sparse editorial
  composition with one visual anchor.
- **Reading mode**: stable long-form typography, quiet source markers, wide
  equation and figure breakouts, and usable no-JavaScript HTML.
- **Instrument mode**: precise lab controls, units, ranges, errors, tables, and
  neutral scientific styling.

The modes share semantic tokens but have different density budgets. Instrument
chrome must not turn the reading surface into a dashboard.

## Incremental rebuild

The intended compiler records a dependency graph:

```text
source checksum
  -> Source IR block
  -> bound claims / objectives / examples
  -> interaction model or chapter fragment
  -> route and search entry
  -> affected audits
```

A source edit changes the affected checksum and dependents without churning
unrelated stable IDs. The pipeline may rebuild the smallest safe closure, while
a full audit remains the release gate.

## Trust boundaries

Sources and repositories are untrusted input. Ingestion reads data but does not
run macros, document actions, package scripts, notebooks, or source repository
code. Source-derived HTML is sanitized or disabled. Public output is blocked
until rights are explicitly cleared, including asset exceptions.

The static tutorial needs no account, analytics, or secret. Optional tutor
adapters remain outside the core build, retrieve from approved content, cite
source blocks, and do not log confidential material by default.

## Audit surfaces

The companion product must keep these truth surfaces separate:

- schema validity;
- source extraction fidelity;
- claim-to-source coverage;
- mathematical or algorithmic model correctness;
- rights status;
- static build and internal-link integrity;
- browser behavior;
- accessibility;
- no-JavaScript behavior;
- offline behavior;
- performance and bundle measurements.

A passing schema check does not imply that an equation matches the source. A
successful static build does not imply that the lab is correct. The consolidated
audit reports each surface separately.
