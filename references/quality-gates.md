# Quality Gates

Apply these gates to a new tutorial, substantial redesign, or release review.
Record the result in `reports/qa.json` or the project's equivalent report. For
a focused change, evaluate the affected gates and preserve existing evidence
for unchanged surfaces; do not impose a full-site review on every edit.

## Gate A. Rights and provenance

Pass criteria:

- The source license, ownership, or user authorization is recorded.
- Public, private, or local-only visibility is explicit.
- Attribution and third-party asset notices are preserved.
- Every substantive chapter section has one or more source references.
- Every widget records source references, assumptions, and epistemic status.
- New examples and external updates are clearly labeled.
- The site does not silently republish an entire restricted source.

Fail conditions:

- Rights are unknown and the full source text or figures are prepared for public deployment.
- A generated claim is presented as a source claim without support.
- A figure is reused without known permission or attribution.

## Gate B. Extraction fidelity

Pass criteria:

- Page count and page-number offsets are verified.
- Heading hierarchy and reading order are checked.
- Equations are compared against rendered PDF pages.
- Figure captions remain attached to the correct figures.
- Tables, code indentation, symbols, units, and footnotes are checked.
- OCR uncertainty is recorded instead of silently guessed.
- Original licensed assets are preferred when available.

Default threshold:

- No known equation, unit, or symbol mismatch in released chapters.
- Every unresolved extraction issue appears in `reports/qa.json`.

## Gate C. Learning design

Pass criteria:

- Each chapter has measurable objectives.
- Each chapter selects a learning macrostructure that matches its assessed
  cognitive task, and the rendered structure matches the declaration.
- Prerequisites are explicit or intentionally empty.
- The chapter has a coherent motivation, explanation, example, and summary.
- Interactions answer concrete learning questions.
- Likely misconceptions are addressed.
- Self-checks provide explanations and remediation.
- The reading path remains coherent without using the tutor.
- Distinct source genres are not flattened into a universal card-slider-quiz
  chapter template.

Use enough objectives and checks to cover the requested cognitive task. When
emitting this bundle's Learning IR, its schema requires three to seven
objectives, at least three retrieval items, and at least one transfer task per
chapter. These schema constraints do not require retrofitting an existing site
or adding filler to a short reference entry during a focused edit.

## Gate D. Interaction correctness

Pass criteria for every substantive widget:

- The learning goal is explicit.
- Controls, units, assumptions, and valid ranges are visible.
- The widget supports prediction, observation, and explanation.
- The domain model is separated from rendering when practical.
- A baseline, boundary, and misconception-revealing test case exist.
- Reset and presets work.
- The static fallback agrees with the default interactive state.
- Invalid states are prevented or explained.
- Linked formula, plot, diagram, and explanation views use the same model.

Fail conditions:

- The result disagrees with a hand-computed test.
- The widget can enter an unexplained impossible state.
- Animation is required to access information and no static alternative exists.

## Gate E. Accessibility

Pass criteria:

- Every page has a document language, title, viewport metadata, one main region, and a clear primary heading.
- Heading order is meaningful.
- All images have appropriate alternative text. Decorative images use empty alternative text.
- Form controls have programmatic labels.
- Buttons have accessible names.
- Keyboard focus is visible.
- Every action is possible without a pointer-only gesture.
- Meaning is not encoded by color alone.
- Dynamic values have a readable text representation.
- Reduced-motion behavior preserves the explanation.
- Text remains understandable at 200 percent zoom and narrow widths.

Representative widths:

- 320, 375, and 414 pixels.
- 768 pixels.
- 1280 and 1440 pixels.

## Gate F. Technical integrity

Pass criteria:

- The production build succeeds.
- Representative pages load without console errors.
- All internal links and anchors resolve.
- Per-chapter widgets load only where needed.
- The core chapter text renders when a widget fails.
- No client bundle contains secrets.
- Search, previous and next links, and remediation links work.
- State serialization restores a valid state when supported.
- Generated build output is reproducible from source.

For a legacy single-manifest site, use the bundled validators:

```bash
python3 scripts/validate_manifest.py data/tutorial-manifest.json
python3 scripts/validate_site.py <production-site-root>
```

Use the target's equivalent checks for other representations. See
[verification.md](verification.md) for script locations and test selection.

## Gate G. Performance and offline behavior

Pass criteria when static or offline delivery is required:

- Core pages and licensed assets are local.
- Search works without a server when promised.
- Large datasets and runtimes are lazy-loaded.
- The first chapter does not download all chapter widgets.
- Layout space is reserved for major media.
- Offline failures are explicit for any optional server-backed feature.

Do not block a release solely on an arbitrary bundle-size target. Record measured sizes and explain large dependencies.

## Gate H. Delivery and transparency

Pass criteria:

- Editable source and production build are included.
- Build and preview commands are documented in the final response or project configuration.
- Source mappings, content/interaction contracts, and the QA report are
  included in the project's chosen representation; legacy sites use
  `tutorial-manifest.json` and `source-map.json`, while new IR projects use
  their linked IR artifacts.
- Implemented and unimplemented chapters are listed.
- Validation commands and results are reported.
- Rights limits, assumptions, extraction uncertainty, and untested behavior are reported.
- A polished home page does not imply coverage that does not exist.

## Default acceptance matrix

Use `pass`, `partial`, `fail`, or `not-applicable`.

```json
{
  "generated_at": "2026-07-20T00:00:00Z",
  "scope": "chapters 1-3",
  "gates": {
    "rights_and_provenance": {
      "status": "pass",
      "evidence": ["License recorded in manifest.", "Source map covers released sections."]
    },
    "extraction_fidelity": {
      "status": "partial",
      "evidence": ["Equations verified for chapters 1-2."],
      "open_items": ["Chapter 3 table on PDF page 74 needs manual review."]
    },
    "learning_design": {"status": "pass", "evidence": []},
    "interaction_correctness": {"status": "pass", "evidence": []},
    "accessibility": {"status": "partial", "evidence": [], "open_items": []},
    "technical_integrity": {"status": "pass", "evidence": []},
    "performance_offline": {"status": "not-applicable", "evidence": []},
    "delivery_transparency": {"status": "pass", "evidence": []}
  },
  "commands": [
    {"command": "npm run build", "exit_code": 0},
    {"command": "python scripts/validate_site.py dist", "exit_code": 0}
  ],
  "known_limitations": []
}
```

## Release rule

Do not describe the project as complete when any released chapter has a `fail` in rights, extraction fidelity, interaction correctness, or technical integrity.

A `partial` release is acceptable when its coverage and limitations are explicit. Use phrases such as "prototype for chapters 1-3" rather than "complete interactive edition."

Also assess the applicable items in [tutorial-slop-test.md](tutorial-slop-test.md). Its pre-emit critique
does not replace these gates; it catches structural and product-quality failures
that may still be schema-valid.
