# Verification

Select verification from the changed behavior and requested delivery. Keep
commands, results, and material limitations in the existing report or handoff;
a small fix does not need a new reporting system.

## Choose the checks

| Change | Relevant evidence |
| --- | --- |
| Skill instructions or README | Frontmatter, local links, package integrity, and a review for conflicting instructions. No generated-site browser matrix. |
| Copy, citation, or localized label | Source/terminology comparison, affected links, and the rendered state when layout or meaning can change. |
| Lab model or input contract | Baseline, boundaries, invalid inputs, declared properties, presets/reset, and static fallback against the same oracle. |
| Layout, navigation, or controls | Affected routes, representative narrow/wide states, keyboard/touch, and relevant no-JavaScript/reduced-motion behavior. |
| New tutorial, major redesign, or release review | Applicable source, model, browser, accessibility, technical, and rights gates across the requested coverage. |

Honor required repository checks. Reuse valid evidence for unchanged surfaces;
rerun when a shared dependency or changed assumption invalidates it. Correct a
failure and rerun affected checks, then finish once the scope is verified.
Do not add tests that only assert documentation wording or recreate the code
under test. An absent browser tool means browser behavior is untested, not pass.

## Skill bundle health

Run when changing or packaging this skill bundle:

```bash
python3 scripts/check_skill_health.py
```

Use `--json` instead when a machine-readable report is needed; both forms run
the same checks. Regenerate `MANIFEST.sha256` after bundle edits and before this
check. A generated tutorial does not need to rerun the skill's own health check.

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

Use the target project's build and validation commands. For a site using this
bundle's legacy `tutorial-manifest.json` format and promising offline delivery:

```bash
python3 scripts/validate_manifest.py data/tutorial-manifest.json
python3 scripts/validate_site.py dist --offline
```

Resolve these scripts from the installed skill directory when the target does
not contain them. Omit `--offline` when offline delivery is outside the product
contract. For four-IR or other source-map projects, use the matching schema and
cross-reference checks instead of inventing a legacy manifest to run a command.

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

For new or changed lab behavior (and all released labs in a full release review):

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

For a new tutorial or release review, exercise the promised behavior across
representative routes. For a focused change, select the affected states:

- production build and local preview;
- 320, 375, 414, 768, 1280, and 1440 CSS-pixel widths;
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

For rights-gate implementation changes, test the following declared-permission
cases. For content releases, check the actual source/asset permissions instead
of assuming these fixtures establish them:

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
