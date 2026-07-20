# Verification

Verification is layered. Keep exact commands, versions, exit codes, artifacts,
and skipped checks in the audit report.

## Skill bundle health

Run:

```bash
python3 scripts/check_skill_health.py
python3 scripts/check_skill_health.py --json
```

The health check covers:

1. `SKILL.md` frontmatter and trigger description;
2. required bundle structure;
3. `agents/openai.yaml`;
4. JSON Schema syntax and identity;
5. JSON/JSONL example syntax;
6. example-to-schema conformance;
7. cross-IR references and model-contract consistency;
8. `MANIFEST.sha256`.

It uses only the Python standard library. It implements the JSON Schema subset
used by this bundle; a companion product should additionally run a maintained
Draft 2020-12 validator.

## Generated tutorial checks

At minimum:

```bash
python3 scripts/validate_manifest.py data/tutorial-manifest.json
python3 scripts/validate_site.py dist --offline
```

These dependency-free checks catch structural manifest, accessibility, and
internal-link defects. They do not prove content fidelity, model correctness,
browser behavior, or WCAG conformance.

## Source and content verification

- Compare equations, units, tables, code, figures, and captions with rendered
  source pages.
- Verify printed and PDF page numbering.
- Review extraction overlay images.
- Confirm every factual claim points to an existing Source IR record.
- Confirm low-confidence evidence is reviewed or visibly marked.
- Confirm quotes are exact, limited, and licensed.
- Confirm illustrative and external content is labeled.
- Review Traditional Chinese terminology, Unicode combining marks, and math
  font shaping visually.

## Model verification

For every lab:

- unit-test the pure domain model;
- test baseline, boundary, misconception, and invalid states;
- implement declared property tests;
- verify unit conversions;
- ensure formula, numeric result, chart, table, and explanation consume the same
  output;
- check presets, reset, and serialized state;
- compare the static fallback with a deterministic oracle.

Do not use a screenshot as proof of model correctness.

## Browser matrix

Exercise:

- production build and local preview;
- 360, 768, 1280, 1440, and 1920 px widths;
- navigation and stable anchors;
- keyboard-only lab sequence;
- visible focus and source drawer focus management;
- retrieval and local progress state;
- reduced motion;
- JavaScript disabled;
- network blocked except localhost;
- browser console errors;
- serious and critical accessibility violations.

Page load alone is not a passing lab test. Manipulate controls and verify the
observable output against a known oracle.

## Rights verification

Test at least:

- unknown rights block public build;
- private-only plus `private_use: true` permits only local/private build;
- cleared plus redistribution permits public build;
- translation false blocks translated output;
- commercial false blocks commercial deployment;
- unresolved asset exception blocks public build.

## Performance

Measure rather than infer:

- reading-shell compressed JavaScript;
- per-lab compressed JavaScript;
- route-level asset loading;
- image dimensions and layout shift;
- search index size;
- optional large runtimes and datasets.

The companion v0.1 targets a reading shell under 200 KB compressed JavaScript
and a Bradley-Terry lab under 300 KB excluding shared framework runtime. Report
the measuring command and exact values.

## Audit status

Use `pass`, `partial`, `fail`, `skipped`, or `unavailable` for individual checks.
Use `not-applicable` only when the product promise truly excludes that surface.
Explain every skip.

Rights, extraction fidelity, interaction correctness, accessibility, and
technical integrity are release gates for content in released scope. Follow the
detailed acceptance matrix in `quality-gates.md`.
