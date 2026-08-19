# Tutorial Creator

`tutorial-creator` is an Agent Skill for building, studying, auditing, and
redesigning source-grounded interactive tutorials from rights-cleared books,
papers, manuals, lecture notes, learning sites, and source repositories.

The skill treats the result as an **evidence-constrained tutorial compiler**:
source evidence is normalized first, learning structure is planned second,
interactions are specified as deterministic models, and presentation is compiled
last. Version 0.2 adds a Hallmark-inspired mode router and learning
macrostructures so different cognitive tasks produce different shapes rather
than color-swapped copies of one chapter template. The output remains useful as
a readable static tutorial when JavaScript, a network connection, or an optional
tutor is unavailable.

## What this repository contains

This repository is the reusable skill bundle, not the full companion compiler.
It contains:

- the operating contract in [`SKILL.md`](SKILL.md);
- four explicit modes: build, study, audit, and redesign;
- eight learning macrostructures with a seven-axis structural fingerprint;
- four-layer IR schemas and safe starter templates;
- a complete Bradley-Terry Interaction IR example;
- design, pedagogy, ingestion, rights, security, and verification references;
- dependency-free validators for tutorial manifests and static HTML;
- a dependency-free health check for the skill bundle;
- a production implementation prompt for building the companion CLI and web
  vertical slice in another repository.

The companion implementation prompt describes a Python/Astro toolchain. Its
features are requirements for that future implementation and are not claimed as
implemented by this bundle.

## Five-minute check

From this directory:

```bash
python3 scripts/check_skill_health.py
python3 scripts/check_skill_health.py --json
python3 scripts/validate_manifest.py examples/tutorial-manifest.json --strict-warnings
python3 scripts/validate_site.py examples/static-site --offline --strict-warnings
```

The health check validates the bundle structure, frontmatter, schemas, examples,
cross-IR references, and `MANIFEST.sha256` without installing Python packages.
The two fixture commands exercise the legacy tutorial-manifest and static-site
validators with zero warnings.

## Use

Install from GitHub:

```bash
npx skills add voidful/tutorial-creator
```

Or copy/upload this directory through the Agent Skills mechanism supported by
your Codex or ChatGPT surface. For a personal Codex installation, place it at
`~/.codex/skills/tutorial-creator/`; for a project-scoped installation, use
`.codex/skills/tutorial-creator/`. Keep the directory intact so `SKILL.md` can
resolve its `references/`, `assets/`, `examples/`, and `scripts/` resources.

Example request:

```text
Use $tutorial-creator to turn this PDF into a private, source-grounded
Traditional Chinese tutorial. Start with one representative chapter, preserve
page-level provenance, and build one interaction only if it improves
understanding.
```

Explicit modes:

```text
tutorial-creator study https://example.org/learning-site
tutorial-creator audit ./existing-tutorial
tutorial-creator redesign ./chapters/memory -- preserve routes and source IDs
```

More task-specific prompts are in
[`CODEX_USAGE_PROMPTS.zh-TW.md`](CODEX_USAGE_PROMPTS.zh-TW.md).

To implement the companion compiler and its synthetic end-to-end fixture, start
Codex in the intended implementation repository and use
[`CODEX_IMPLEMENTATION_PROMPT.md`](CODEX_IMPLEMENTATION_PROMPT.md).

## Package map

```text
tutorial-creator/
├── SKILL.md
├── README.md
├── IMPLEMENTATION_PLAN.zh-TW.md
├── CODEX_IMPLEMENTATION_PROMPT.md
├── CODEX_USAGE_PROMPTS.zh-TW.md
├── ARCHITECTURE.md
├── references/
├── assets/
│   ├── schemas/
│   └── templates/
├── examples/
├── scripts/
├── agents/openai.yaml
├── MANIFEST.sha256
├── CHANGELOG.md
└── LICENSE
```

## Rights warning

Unknown rights are not permission. For sources without clear redistribution and
derivative-work permission, make a private/local companion, paraphrase rather
than republish, use limited quotations, and preserve precise citations. Public
builds must pass the rights gate described in
[`references/licensing-security.md`](references/licensing-security.md).

## Version

The skill bundle is versioned as `0.2.0`. Source, Learning, Interaction, Book,
and Rights IR schemas remain `0.1.0`; Design IR is `0.2.0` because learning
structure and fingerprint fields are now normative. See
[`CHANGELOG.md`](CHANGELOG.md) for changes and
[`IMPLEMENTATION_PLAN.zh-TW.md`](IMPLEMENTATION_PLAN.zh-TW.md) for the boundary
between this skill package and the companion product roadmap.

## Design reference

Version 0.2 adapts the structure-before-surface method, explicit mode routing,
study boundary, and anti-template validation approach from
[Hallmark](https://github.com/Nutlope/hallmark) (MIT). Tutorial Creator defines
its own learning macrostructures, evidence model, rights gates, IR schemas, and
verification contract; it does not include Hallmark's theme catalog, site,
brand, or visual assets.
