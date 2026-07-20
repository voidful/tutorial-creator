# Tutorial Manifest

Use `data/tutorial-manifest.json` as the explicit learning graph and production contract. The manifest should be readable by both humans and tooling. It must not contain extracted book text in bulk.

## 1. Complete example

```json
{
  "schema_version": "1.0",
  "book": {
    "id": "example-book",
    "title": "Example Book",
    "language": "en",
    "authors": ["Example Author"],
    "publication_date": "2024-01-01",
    "source": {
      "type": "pdf",
      "path": "sources/example-book.pdf",
      "page_count": 240,
      "printed_page_offset": 12,
      "license": "CC-BY-4.0",
      "visibility": "public"
    }
  },
  "audience": {
    "level": "graduate",
    "description": "Learners with basic linear algebra and programming experience.",
    "prerequisites": ["linear-algebra", "python"]
  },
  "site": {
    "title": "Example Book, Interactive Edition",
    "locale": "en-US",
    "deployment": "static",
    "offline": true,
    "search": true,
    "progress_storage": "local"
  },
  "chapters": [
    {
      "id": "ch01",
      "title": "A Quantitative Foundation",
      "source_pages": [13, 36],
      "estimated_minutes": 35,
      "objectives": [
        "Compute the main terms in the resource budget.",
        "Explain which variable dominates in two operating regimes."
      ],
      "prerequisites": [],
      "concepts": [
        {
          "id": "ch01-resource-budget",
          "title": "Resource budget",
          "kind": "quantitative",
          "source_refs": ["book-pdf:p18-p23", "book-pdf:eq-1.3"],
          "epistemic_status": "source",
          "misconceptions": [
            "Every term scales at the same rate."
          ],
          "interaction": {
            "type": "calculator",
            "learning_goal": "The learner can identify the dominant term as the workload changes.",
            "predict_prompt": "Which term will dominate after the batch size doubles?",
            "assumptions": [
              "All sizes use decimal gigabytes."
            ],
            "controls": [
              {
                "id": "batch-size",
                "label": "Batch size",
                "unit": "examples",
                "type": "range-number",
                "min": 1,
                "max": 64,
                "step": 1,
                "default": 8
              }
            ],
            "observables": [
              {
                "id": "total-memory-gb",
                "label": "Total memory",
                "unit": "GB"
              }
            ],
            "presets": [
              {
                "id": "baseline",
                "label": "Baseline",
                "state": {"batch-size": 8}
              }
            ],
            "test_cases": [
              {
                "name": "baseline",
                "inputs": {"batch-size": 8},
                "expected": {"total-memory-gb": 42.0},
                "tolerance": 0.01
              }
            ]
          }
        }
      ],
      "self_checks": [
        {
          "id": "ch01-check-dominant-term",
          "type": "single-choice",
          "prompt": "Which term dominates in the high-batch regime?",
          "options": {
            "a": "Term A",
            "b": "Term B",
            "c": "Both remain equal"
          },
          "answer": "b",
          "explanation": "Term B grows linearly with batch size while Term A is constant.",
          "source_refs": ["book-pdf:p21-p23"],
          "remediation": "#ch01-resource-budget"
        }
      ]
    }
  ],
  "grounded_tutor": {
    "enabled": false,
    "citation_required": true,
    "retrieval_scope": ["current-section", "current-chapter", "book"]
  }
}
```

## 2. Required top-level fields

- `schema_version`: currently `1.0`.
- `book`: source identity and rights metadata.
- `audience`: target learner and prerequisites.
- `chapters`: ordered learning path.

Recommended fields are `site` and `grounded_tutor`.

## 3. Identifier rules

Use stable lowercase identifiers:

```text
^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$
```

Examples:

- `ch01`
- `ch01-memory-budget`
- `appendix-a-collectives`

Identifiers must be unique across chapters, concepts, and self-checks. Do not derive an identifier from a translated title if later translation changes could break links.

## 4. Page and source-reference rules

`source_pages` is a two-element inclusive PDF page range:

```json
"source_pages": [13, 36]
```

Use PDF file page numbers, not only printed page labels. Store a printed-page offset separately when needed.

Use source references in this form:

```text
<source-id>:p<start>-p<end>
<source-id>:fig-<id>
<source-id>:table-<id>
<source-id>:eq-<id>
<source-id>:code-<id>
```

Examples:

```text
book-pdf:p42-p45
book-pdf:fig-3.2
book-pdf:eq-7
```

A generated section or interaction may have several references. Keep the range as narrow as possible.

## 5. Epistemic-status rules

Use one of:

- `source`: directly stated or shown by the source.
- `derived`: logically or mathematically derived from the source.
- `illustrative`: a new example created for teaching.
- `external`: supplementary material from a separately cited source.

A `derived` item should name its assumptions. An `external` item should include a date when temporal drift matters.

## 6. Chapter rules

Every chapter must include:

- `id`
- `title`
- `source_pages`
- At least one measurable `objective`
- `concepts`

Recommended:

- Two to five objectives.
- Explicit prerequisites.
- An estimated study time.
- Two or more self-checks for a substantial chapter.
- A summary and transfer task in the content layer.

Objectives should use observable verbs such as compute, compare, predict, derive, diagnose, or explain. Avoid "understand" as the only verb.

## 7. Concept rules

Every substantive concept should include:

- A stable ID and title.
- One or more source references.
- A concept kind.
- Misconceptions when known.
- An interaction only when manipulation or observation improves learning.

Suggested `kind` values:

```text
quantitative
process
structure
algorithm
trade-off
proof
classification
evidence
```

## 8. Interaction rules

Supported interaction types include:

```text
none
calculator
plot
simulator
animation
stepper
explorable-diagram
comparison
configuration-explorer
code-trace
sandbox
derivation
concept-map
card-sort
quiz
data-explorer
```

A substantive interaction must define:

- `type`
- `learning_goal`
- `source_refs`, either at interaction or concept level
- `controls`, when the learner changes state
- `observables`
- `assumptions`
- `test_cases` for numerical or algorithmic behavior

Strongly recommended:

- `predict_prompt`
- Presets
- Reset behavior
- State serialization behavior
- Accessibility notes

## 9. Self-check rules

A self-check should contain:

- A stable ID.
- A prompt.
- An answer or grading rule.
- Immediate explanation.
- Source references.
- A remediation target.

Distractors should correspond to plausible misconceptions. Do not write distractors that are obviously nonsensical.

## 10. Source map

Create `data/source-map.json` to connect generated artifacts to provenance. Example:

```json
{
  "schema_version": "1.0",
  "items": [
    {
      "artifact_id": "ch01-section-formal-model",
      "artifact_type": "section",
      "source_refs": ["book-pdf:p18-p21"],
      "epistemic_status": "source",
      "notes": "Paraphrased with equation notation preserved."
    },
    {
      "artifact_id": "ch01-resource-budget",
      "artifact_type": "widget",
      "source_refs": ["book-pdf:p18-p23", "book-pdf:eq-1.3"],
      "epistemic_status": "derived",
      "assumptions": ["Decimal gigabytes are used."],
      "tests": ["tests/resource-budget.test.ts"]
    }
  ]
}
```

Create entries for:

- Generated chapter sections.
- Reused or recreated figures.
- Equations used in calculations.
- Widget domain models.
- New examples.
- External update notes.

## 11. Versioning

Increment the manifest version when the structure changes. Keep migrations or document breaking changes when an existing site consumes the manifest.

Do not use the manifest as an opaque dump of implementation details. It should describe learning intent, source grounding, and testable behavior.
