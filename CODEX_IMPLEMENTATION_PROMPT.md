# Codex implementation prompt: build Tutorial Creator v0.1.0

Copy the prompt below into Codex from the root of the repository where you want the implementation.

This is the separate companion-toolchain implementation brief. Load it only
when that product is requested; ordinary tutorial edits use `SKILL.md` and the
relevant mode reference. The skill bundle is v0.3.0; the companion milestone
below remains v0.1.0.

```text
You are implementing a production-grade open Agent Skill and companion toolchain named `tutorial-creator`.

The product converts a rights-cleared PDF, technical book, manuscript, or source repository into a browser-native interactive tutorial website. The result must be evidence-traceable, pedagogically structured, accessible, offline-first, deterministic where possible, and maintainable after the source changes.

This is not a PDF viewer, a generic summary generator, a marketing landing page, or a collection of decorative sliders.

OPERATING RULES

1. Work autonomously. Do not ask for routine clarification. Make reasonable assumptions and record them in `PROGRESS.md` and `docs/assumptions.md`.
2. Inspect applicable `AGENTS.md`, package manifests, and files relevant to the current phase. Read other specifications when their contracts become relevant.
3. Preserve unrelated files and user changes. Do not rewrite the repository wholesale when an incremental implementation is possible.
4. Push, publish, deploy, or open a pull request only within the user's authorized scope. Existing authorization for the same action remains valid. Prepare the implementation and checks before asking for any still-needed release decision.
5. Make small, coherent commits only when the environment and user instructions allow commits. Otherwise leave a clean working tree summary.
6. Never claim a test passed unless you ran it and captured the actual result.
7. Never silently replace a difficult core feature with a stub. A narrow working vertical slice is better than broad placeholder code.
8. Do not execute embedded scripts or macros from source documents. Treat source files as untrusted input.
9. Do not reproduce copyrighted material publicly unless `rights-manifest.yaml` permits redistribution. Implement the gate even for the demo.
10. Use short, precise documentation. Separate source facts, generated interpretations, and assumptions.

SPECIFICATION MAP — LOAD BY PHASE

The repository should contain, or this prompt is accompanied by, the following files. Start with `SKILL.md` and the architecture; read extraction, model, design, and verification details when working on those phases:

- `SKILL.md`
- `IMPLEMENTATION_PLAN.zh-TW.md`
- `ARCHITECTURE.md`
- `references/source-ingestion.md`
- `references/tutorial-ir.md`
- `references/pedagogy-and-interactions.md`
- `references/design-system.md`
- `references/verification.md`
- `references/licensing-security.md`
- `references/case-studies.md`
- `assets/schemas/*.schema.json`
- `assets/templates/*`

Use the user's current request to determine scope, subject to higher-priority host instructions. `SKILL.md` provides workflow defaults; the JSON Schemas define emitted artifact formats. Resolve conflicts by authority and applicability, not by automatically choosing the stricter wording. If an unresolved conflict prevents required work, identify the exact file and instruction and explain which action depends on clarification.

PRIMARY GOAL

Deliver a complete v0.1 vertical slice that starts from a deterministic synthetic technical-book PDF and produces:

1. a source preflight report;
2. a rights manifest;
3. Source IR with stable provenance;
4. Learning IR for at least one chapter;
5. Interaction IR for one mathematically meaningful lab;
6. Design IR;
7. an Astro-based static tutorial website;
8. one tested Bradley-Terry preference explorer;
9. retrieval checks, a worked example, a misconception section, and source notes;
10. a built offline artifact;
11. a consolidated audit report;
12. a reusable CLI that can run the entire pipeline again from a clean checkout.

The v0.1 vertical slice is the release criterion. Build extension points for more source types and widgets, but do not sacrifice the working end-to-end path.

DEFAULT TECHNICAL PROFILE

Use this profile unless the repository already has a compatible established stack:

- Python 3.12 or newer.
- `uv` for Python environment and lock management when available.
- Typer for the CLI.
- Pydantic v2 for internal models.
- PyMuPDF for PDF page, text, image, and bounding-box access.
- `pypdf` for metadata and PDF-level inspection where useful.
- Node.js 22 or the repository's supported LTS version.
- `pnpm` for JavaScript package management when available.
- Astro for static routes and content.
- MDX for chapters.
- React islands for interactive labs.
- TypeScript with `strict: true`.
- Zod for browser-side Interaction IR validation.
- KaTeX for math.
- Shiki for code highlighting.
- Pagefind for static search.
- D3 or Observable Plot only inside widgets that require data visualization.
- Vitest for TypeScript unit tests.
- Pytest for Python tests.
- Playwright for browser tests.
- axe-core or an equivalent Playwright integration for accessibility checks.

Do not use a remote CDN at runtime. Bundle or vendor all required runtime assets through the package manager. Do not copy font files from the host system. Prefer a system font stack or properly licensed project dependencies.

TARGET REPOSITORY LAYOUT

Adapt to existing conventions where necessary, but preserve the logical boundaries below:

.
├── SKILL.md
├── README.md
├── AGENTS.md
├── PROGRESS.md
├── CHANGELOG.md
├── LICENSE
├── pyproject.toml
├── uv.lock
├── package.json
├── pnpm-lock.yaml
├── docs/
│   ├── architecture.md
│   ├── assumptions.md
│   ├── cli.md
│   ├── authoring.md
│   ├── security.md
│   └── adr/
│       └── 0001-four-ir-pipeline.md
├── python/
│   └── tutorial_creator/
│       ├── __init__.py
│       ├── cli.py
│       ├── config.py
│       ├── manifests.py
│       ├── models/
│       │   ├── source_ir.py
│       │   ├── learning_ir.py
│       │   ├── interaction_ir.py
│       │   └── design_ir.py
│       ├── preflight/
│       │   └── pdf.py
│       ├── ingest/
│       │   ├── pdf.py
│       │   ├── markdown.py
│       │   └── repository.py
│       ├── normalize/
│       │   ├── reading_order.py
│       │   ├── figures.py
│       │   ├── equations.py
│       │   └── citations.py
│       ├── learning/
│       │   ├── compiler.py
│       │   ├── concepts.py
│       │   ├── objectives.py
│       │   └── assessments.py
│       ├── interactions/
│       │   ├── selector.py
│       │   └── compiler.py
│       ├── scaffold/
│       │   └── astro_project.py
│       └── audits/
│           ├── schemas.py
│           ├── provenance.py
│           ├── rights.py
│           └── summary.py
├── web/
│   ├── astro.config.mjs
│   ├── tsconfig.json
│   ├── package.json
│   ├── src/
│   │   ├── content.config.ts
│   │   ├── content/
│   │   │   └── chapters/
│   │   ├── layouts/
│   │   ├── pages/
│   │   ├── components/
│   │   │   ├── reading/
│   │   │   ├── learning/
│   │   │   ├── source/
│   │   │   └── widgets/
│   │   ├── widgets/
│   │   │   ├── registry.ts
│   │   │   └── bradley-terry/
│   │   │       ├── model.ts
│   │   │       ├── schema.ts
│   │   │       ├── BradleyTerryExplorer.tsx
│   │   │       ├── StaticFallback.astro
│   │   │       └── model.test.ts
│   │   ├── styles/
│   │   │   ├── tokens.css
│   │   │   ├── global.css
│   │   │   └── print.css
│   │   └── lib/
│   └── tests/
│       ├── chapter.spec.ts
│       ├── accessibility.spec.ts
│       ├── no-js.spec.ts
│       └── offline.spec.ts
├── assets/
│   ├── schemas/
│   └── templates/
├── fixtures/
│   └── synthetic-book/
│       ├── generate_fixture.py
│       ├── expected/
│       └── rights-manifest.yaml
├── examples/
│   └── bradley-terry-book/
├── scripts/
│   ├── check_skill_health.py
│   ├── check_repository_health.py
│   └── run_e2e_demo.sh
└── tests/
    ├── python/
    └── fixtures/

Do not create empty directories merely to match the tree. Create the files needed by the working pipeline. Document intentional omissions.

NORMATIVE PRODUCT ARCHITECTURE

Implement four persistent intermediate representations.

1. Source IR
   - Immutable extraction evidence.
   - One JSON object per line in `ir/source.jsonl`.
   - Stable source IDs.
   - Page, section, block type, text or structured payload, bounding box, extraction method, confidence, checksum, and provenance.
   - Use deterministic IDs based on source version, chapter, page, block type, and local sequence. Avoid random UUIDs.

2. Learning IR
   - One JSON document in `ir/learning.json`.
   - Audience, prerequisites, measurable objectives, concepts, dependency edges, source-bound claims, worked examples, misconceptions, retrieval items, transfer tasks, interaction candidates, and human review items.

3. Interaction IR
   - One JSON document per lab in `ir/interactions/`.
   - Learning goal, source bindings, input ranges and units, deterministic model, output views, explanatory feedback, prediction-before-reveal policy, tests, accessibility behavior, static fallback, lazy-load policy, and telemetry policy.

4. Design IR
   - One JSON document in `ir/design.json`.
   - Semantic tokens, type and spacing scales, page-role to layout-family mapping, density budgets, lab chrome, motion, accessibility constraints, and prohibited visual patterns.
   - Compile Design IR into CSS custom properties and reusable component policy. Do not scatter arbitrary design values across components.

Implement schema validation at every pipeline boundary. On invalid data, fail with actionable errors that include the file, JSON path, expected value, and actual value.

CLI CONTRACT

Implement a `tutorial-creator` CLI with these commands:

1. `tutorial-creator init PROJECT_DIR`
   - Create a project skeleton.
   - Write example manifests with safe placeholder values clearly marked as unresolved.
   - Never mark rights as cleared by default.

2. `tutorial-creator preflight SOURCE --project PROJECT_DIR`
   - Inspect a PDF.
   - Report page count, metadata, page labels when available, textuality, sampled text coverage, image count, probable scanned pages, ToC candidates, and source classification.
   - Write `reports/preflight.json` and `reports/preflight.md`.
   - Do not OCR in preflight.

3. `tutorial-creator ingest --project PROJECT_DIR`
   - Read the project manifest.
   - Ingest the configured source.
   - Create Source IR and extracted assets.
   - Produce extraction coverage and low-confidence reports.

4. `tutorial-creator plan --project PROJECT_DIR [--chapter CHAPTER_ID]`
   - Create deterministic Learning IR from a checked-in chapter blueprint for the fixture.
   - Provide clean extension interfaces for future LLM-assisted planning, but do not require an LLM for the demo.
   - Validate that every factual claim has at least one Source IR binding.
   - Score interaction candidates.

5. `tutorial-creator scaffold --project PROJECT_DIR [--chapter CHAPTER_ID]`
   - Generate or update the Astro content and data files.
   - Preserve manual edits using generated-file boundaries or a deterministic generated directory.
   - Do not overwrite hand-authored files silently.

6. `tutorial-creator build --project PROJECT_DIR`
   - Validate rights, all IRs, content bindings, and required assets.
   - Refuse a public build when rights are unresolved.
   - Allow a private local build only when the manifest explicitly says `private_use: true`.
   - Run the Astro production build and Pagefind indexing.

7. `tutorial-creator audit --project PROJECT_DIR`
   - Run static, provenance, rights, Python, TypeScript, browser, accessibility, no-JS, offline, and performance checks that are available.
   - Produce `reports/audit-summary.json` and `reports/audit-summary.md`.
   - Return non-zero when a release-gating check fails.

8. `tutorial-creator preview --project PROJECT_DIR`
   - Start a local preview using the built static artifact.
   - Print the local URL and the exact command used.

9. `tutorial-creator all SOURCE --output PROJECT_DIR [--chapter CHAPTER_ID]`
   - Run init, preflight, ingest, plan, scaffold, build, and audit.
   - Make reruns idempotent.
   - Preserve generated artifacts and logs for diagnosis.

Add `--json` to commands whose output can be machine-readable. Add `--verbose` for diagnostics. Errors must be concise by default and detailed in verbose mode.

RIGHTS GATE

Implement `rights-manifest.yaml` and its validator.

Required fields:

- title;
- author;
- source version;
- copyright holder;
- license identifier or `custom`;
- allowed private use;
- allowed redistribution;
- allowed derivative work;
- allowed translation;
- allowed commercial use;
- attribution text;
- asset exceptions;
- reviewer;
- review date;
- status: `unknown`, `private-only`, `cleared`, or `blocked`.

Rules:

- `init` creates `status: unknown`.
- Public build requires `status: cleared` and `redistribution: true`.
- Translation output requires `translation: true`.
- Commercial deployment requires `commercial: true`.
- Any unresolved asset exception blocks public build.
- The demo fixture may use an original synthetic text under MIT or CC0. It must not copy substantial text from any reference book.

PDF PREFLIGHT AND INGESTION

Implement the digital-PDF vertical slice. Do not implement OCR as a hidden fallback.

Preflight must:

- open the PDF safely;
- never execute document actions;
- record metadata;
- count pages;
- sample text extraction on every page for small fixtures or a deterministic sample for large PDFs;
- classify pages as text-rich, mixed, or image-only using documented thresholds;
- inspect embedded images and ToC information when available;
- emit warnings for encrypted, malformed, or suspicious PDFs;
- record source SHA-256.

Ingestion must:

- extract headings and paragraphs from the synthetic fixture;
- preserve page and bounding-box provenance;
- extract one equation block and one figure or diagram block;
- remove deterministic fixture headers and footers using explicit rules;
- preserve reading order;
- create stable IDs and checksums;
- write extracted assets under a content-addressed or stable path;
- never guess missing text;
- mark unsupported or low-confidence blocks for review.

Create a debug command or report that renders page images with block bounding boxes overlaid. This can be a Python script that produces PNG files for review.

SYNTHETIC FIXTURE

Create `fixtures/synthetic-book/generate_fixture.py` using a project dependency or a small, well-documented PDF generator. The fixture must be original and contain:

- cover and rights page;
- a table of contents;
- one chapter titled "Preference Models";
- a short introduction to pairwise preferences;
- the Bradley-Terry probability equation;
- one worked numeric example;
- a simple source-generated sigmoid figure with a caption;
- a small comparison table;
- a code listing or pseudocode block;
- a misconception callout;
- page headers, footers, and page numbers that ingestion must remove;
- enough layout variation to exercise block extraction without becoming an OCR project.

Generate the expected Source IR fixture from known source data when practical. Tests should compare semantic fields and stable IDs, not fragile binary PDF bytes.

LEARNING COMPILER

For the synthetic chapter, produce a complete Learning IR with:

Audience:
- technical learner familiar with basic probability and functions.

Objectives:
- calculate pairwise preference probability from two reward values;
- explain why only reward difference matters;
- verify common-shift invariance;
- explain swap-complement behavior;
- diagnose the misconception that absolute reward magnitude controls certainty.

Concepts:
- scalar reward;
- pairwise preference;
- logit difference;
- sigmoid;
- invariance;
- numerical saturation.

Worked example:
- reward winner = 2, reward loser = 0;
- probability approximately 0.8807970779;
- show each calculation step.

Retrieval items:
- one recall item;
- one explanation item;
- one transfer item.

Misconception:
- adding 100 to both rewards increases certainty.
- Explain why it is false and bind the explanation to source evidence.

Interaction candidate:
- Bradley-Terry parameter explorer with a score at or above the build threshold.

The compiler may read a checked-in chapter planning template for deterministic v0.1 behavior. Architect the interface so an LLM-assisted compiler can be added later. Keep the deterministic fixture path as a permanent regression test.

BRADLEY-TERRY INTERACTION

Implement a production-quality lab. Separate the mathematical model from the React UI.

Model:

- `delta = rewardWinner - rewardLoser`;
- `p = sigmoid(delta / temperature)`;
- use a numerically stable sigmoid implementation;
- require `temperature > 0`;
- expose a pure function with typed inputs and result;
- never compute the same formula independently in multiple components.

Controls:

- winner reward from -8 to 8, step 0.1;
- loser reward from -8 to 8, step 0.1;
- optional temperature from 0.25 to 4, step 0.05;
- direct numeric input paired with each slider;
- presets: equal, small gap, gap of 2, swapped, saturated positive, saturated negative;
- reset button;
- copy-shareable state using URL query or hash without a server.

Views:

- the equation with substituted values;
- delta value;
- probability and percentage;
- sigmoid curve with the current point;
- a compact comparison of original and swapped states;
- an invariance demo that adds a common offset;
- explanatory text generated from deterministic rules, not an LLM.

Learning sequence:

1. Ask the learner to predict whether a common offset changes probability.
2. Let the learner manipulate rewards.
3. Reveal the probability and curve.
4. Offer an invariance check.
5. Ask for a short explanation locally. Do not upload it.
6. Show a concise canonical explanation.

Tests:

- equal rewards produce 0.5;
- delta 2, temperature 1 produces approximately 0.8807970779;
- common-shift invariance for representative values;
- swap complement within numerical tolerance;
- monotonicity in delta;
- probabilities remain finite and in [0, 1] for extreme inputs;
- invalid temperature is rejected;
- UI preset values match their labels;
- static fallback contains the equation, worked example, and invariance explanation.

Accessibility:

- all controls have visible labels and units;
- sliders have associated numeric inputs;
- all functions are keyboard accessible;
- chart has a textual summary and a data table;
- result updates use a polite live region only for explicit interactions;
- reduced motion disables animated transitions;
- do not encode winner and loser only by color;
- touch targets meet the product contract.

WEB EXPERIENCE

Implement three coordinated visual modes.

1. Orientation mode
   - Used on the homepage and chapter opener.
   - Sparse editorial composition.
   - Generous negative space.
   - One restrained accent hue.
   - One mathematical or visual anchor.
   - No commercial hero pattern or call-to-action clutter.

2. Reading mode
   - Used for prose, equations, worked examples, figures, code, and references.
   - Primary line length around 60 to 72 characters.
   - Stable hierarchy and an 8-point spacing rhythm.
   - Wide breakouts for figures and labs.
   - Source markers are visible but quiet.
   - Core content renders in static HTML.

3. Instrument mode
   - Used for labs.
   - Neutral, precise, and explicit.
   - Controls show units, valid ranges, defaults, disabled states, and errors.
   - Avoid glassmorphism, thick shadows, excessive rounded cards, decorative gradients, and dashboard density.

Create Design IR first. Compile tokens into CSS custom properties. Use semantic names such as `--surface-reading`, `--text-primary`, `--accent-active`, and `--border-subtle`. Do not expose raw color values throughout components.

PAGES AND COMPONENTS

The vertical slice must include:

Homepage:
- title, author, source version, and license;
- one-sentence tutorial promise;
- chapter card;
- concept map or learning path;
- lab index;
- links to glossary, bibliography, and source information.

Chapter page:
- chapter thesis;
- estimated effort;
- prerequisites;
- three to seven objectives;
- concept map;
- source-faithful sections;
- one worked example;
- Bradley-Terry lab;
- three retrieval checks;
- one misconception section;
- one transfer task;
- concise summary;
- glossary terms;
- source and license notes.

Source drawer or source note:
- source block ID;
- source page;
- section path;
- extraction method;
- confidence;
- source image or bounding-box link when present.

Review mode:
- a query parameter or local toggle that reveals provenance markers and low-confidence warnings;
- no editing is required in v0.1.

Local learning state:
- chapter completion;
- retrieval item responses;
- prediction response;
- optional notes;
- stored only in local browser storage;
- export and clear controls;
- never require an account.

NO-JAVASCRIPT AND OFFLINE CONTRACT

With JavaScript disabled:

- homepage and chapter prose remain readable;
- equations, figures, captions, worked example, retrieval questions, summary, glossary, and source notes remain present;
- the lab is replaced by a complete static fallback;
- navigation works.

Offline:

- the production build must not require external CDNs, analytics, fonts, images, scripts, or styles;
- a local static server must serve the complete artifact;
- the browser test should block network access except localhost and still pass core navigation and chapter reading;
- Pagefind search should work from the built artifact when served locally.

PROVENANCE CONTRACT

Every factual claim in generated chapter content must have one or more Source IR IDs.

Implement a content representation that keeps these bindings machine-readable. Acceptable approaches include:

- MDX components such as `<Claim sources={[...]}>`;
- generated frontmatter maps;
- a sidecar JSON document keyed by content ID.

The audit must fail when:

- a factual claim has no source;
- a source ID does not exist;
- a figure, table, equation, or code block lacks provenance;
- generated explanatory text is marked as a direct quote;
- a source confidence below the release threshold is silently published without a review marker.

Do not require a source binding for clearly labeled navigation text, UI instructions, or original practice questions. Do require source bindings for their answer explanations when those explanations assert facts from the book.

ACCESSIBILITY RELEASE GATE

Target WCAG 2.2 AA.

At minimum, test:

- semantic landmarks;
- skip link;
- heading order;
- accessible names;
- keyboard navigation;
- visible focus;
- contrast;
- 44 by 44 CSS pixel primary touch targets;
- slider alternatives;
- chart summary and table;
- reduced motion;
- dialog or drawer focus management;
- no serious or critical axe violations.

Treat accessibility failures as release blockers, not warnings.

SECURITY REQUIREMENTS

- Sanitize any source-derived HTML.
- Disable raw HTML in Markdown by default or use a strict allowlist.
- Add a restrictive Content Security Policy compatible with the static site.
- Avoid `eval`, `new Function`, inline executable source content, and uncontrolled `dangerouslySetInnerHTML`.
- Do not execute source repository scripts during ingestion.
- Do not embed secrets in the client.
- Keep the demo fully local and deterministic.
- Add dependency lockfiles and a documented dependency-audit command.

PERFORMANCE REQUIREMENTS

- Reading shell target: less than 200 KB compressed JavaScript.
- Bradley-Terry lab target: less than 300 KB compressed JavaScript, excluding shared framework runtime.
- Lab must load as an island only on the chapter that uses it.
- Do not preload all labs on the homepage.
- Give images explicit dimensions.
- Avoid layout shift around equations and figures.
- Add a build-size report. Fail only on clearly defined release thresholds, not on estimates.

AUDIT COMMAND

Create a single repository-level command such as:

- `make audit`, or
- `pnpm audit:tutorial`, or
- `uv run tutorial-creator audit ...`.

It must orchestrate:

1. skill health;
2. Python lint and type checks;
3. Python tests;
4. schema validation;
5. rights audit;
6. provenance audit;
7. TypeScript lint and type checks;
8. TypeScript tests;
9. Astro production build;
10. Pagefind build;
11. Playwright responsive tests;
12. axe tests;
13. no-JS test;
14. offline test;
15. bundle-size report;
16. final Markdown and JSON summary.

Capture tool versions and commands in the report. Clearly mark checks as passed, failed, skipped, or unavailable. A missing optional tool may be skipped only when the core release contract is still testable. Explain every skip.

CI

Add a GitHub Actions workflow that:

- installs pinned Python and Node versions;
- installs from lockfiles;
- regenerates the synthetic fixture if deterministic enough, or uses a checked-in fixture with checksum;
- runs repository health;
- runs the full vertical-slice pipeline;
- runs unit and browser tests;
- uploads audit reports and Playwright artifacts on failure;
- does not deploy.

DOCUMENTATION

Write:

1. `README.md`
   - product purpose;
   - installation;
   - five-minute demo;
   - CLI commands;
   - output structure;
   - rights warning;
   - architecture summary;
   - test and audit commands.

2. `docs/architecture.md`
   - four IRs;
   - data flow;
   - generated versus authored boundaries;
   - widget registry;
   - incremental rebuild design;
   - security boundaries.

3. `docs/authoring.md`
   - chapter contract;
   - source binding syntax;
   - widget spec authoring;
   - static fallback authoring;
   - translation and glossary conventions.

4. `docs/cli.md`
   - all commands, options, exit codes, and examples.

5. `docs/security.md`
   - threat model;
   - untrusted source policy;
   - CSP;
   - code execution policy;
   - secret handling.

6. `docs/adr/0001-four-ir-pipeline.md`
   - context;
   - decision;
   - alternatives rejected, including direct PDF-to-HTML;
   - consequences.

7. `PROGRESS.md`
   - phase status;
   - completed items;
   - current blockers;
   - exact commands run;
   - test results;
   - deferred work.

Do not fill documentation with aspirational features that are absent from the code. Mark future work clearly.

IMPLEMENTATION ORDER

Follow this order. Keep the repository runnable at the end of each phase.

Phase 0. Inventory and plan
- Inspect current repo.
- Write or update `PROGRESS.md`.
- Write ADR 0001.
- Confirm available tool versions.
- Establish lint, format, typecheck, and test commands.

Phase 1. Schemas and Python models
- Install or preserve the supplied JSON Schemas.
- Implement Pydantic equivalents.
- Add cross-field validators.
- Add valid and invalid fixtures.
- Add schema round-trip tests.

Phase 2. Rights and project manifests
- Implement book and rights manifests.
- Implement public/private build gate.
- Add CLI `init` and tests.

Phase 3. Synthetic fixture and PDF preflight
- Generate the original fixture.
- Implement preflight.
- Add deterministic report tests.

Phase 4. Source ingestion
- Implement digital-PDF block extraction.
- Implement stable IDs and checksums.
- Extract the fixture equation and figure.
- Create page-overlay debug output.
- Add coverage and provenance tests.

Phase 5. Learning and interaction IR
- Compile the fixture chapter.
- Add objectives, concepts, claims, examples, misconception, retrieval items, and interaction candidate.
- Validate all bindings.
- Emit Bradley-Terry Interaction IR and Design IR.

Phase 6. Astro vertical slice
- Build homepage and chapter route.
- Render source-bound content.
- Add concept map, source drawer, glossary, bibliography, and local progress.
- Add static fallback.

Phase 7. Bradley-Terry lab
- Implement pure model.
- Implement tests and property tests.
- Implement accessible React island.
- Add prediction and invariance sequence.
- Add URL state.

Phase 8. Audits
- Add static, rights, provenance, browser, axe, no-JS, offline, and size audits.
- Produce consolidated reports.

Phase 9. End-to-end automation
- Implement `all`.
- Implement clean-checkout demo script.
- Add CI.
- Run the documented local build, validation, and fixture commands relevant to this milestone. Installation, migration, publishing, and deployment examples run only when included in the authorized task.

Phase 10. Final hardening
- Remove dead code and placeholders.
- Check error messages.
- Check generated/authored boundaries.
- Check rerun idempotence.
- Check license notices.
- Update changelog and progress.

TEST MATRIX

Python unit tests:
- manifest validation;
- rights gates;
- PDF classification;
- stable source IDs;
- header and footer removal;
- block ordering;
- equation record;
- figure record;
- Source IR serialization;
- Learning IR source-binding validation;
- interaction score threshold;
- audit summary status propagation.

TypeScript unit tests:
- Interaction IR parsing;
- stable sigmoid;
- equal rewards;
- delta 2 oracle;
- common-shift invariance;
- swap complement;
- monotonicity;
- extreme values;
- invalid temperature;
- URL state parsing;
- preset correctness.

Browser tests:
- homepage and chapter navigation;
- chapter content at 320, 375, 414, 768, 1280, and 1440 CSS-pixel widths;
- no unexpected horizontal overflow;
- keyboard-only lab operation;
- visible focus;
- source drawer focus management;
- retrieval item local state;
- export and clear learning state;
- reduced motion;
- no-JS chapter content and static lab fallback;
- offline local navigation;
- axe with no serious or critical violations.

End-to-end tests:
- clean project initialization;
- preflight fixture;
- ingest fixture;
- plan fixture;
- scaffold fixture;
- build fixture;
- audit fixture;
- rerun the same pipeline and verify deterministic semantic outputs;
- change one source sentence and verify the affected checksum and dependent claim change without unrelated ID churn.

DEFINITION OF DONE

Do not call v0.1 complete until all of the following are true:

- `SKILL.md` health check passes.
- A clean checkout can install dependencies from lockfiles.
- The synthetic PDF is original and reproducible or checksum-pinned.
- `tutorial-creator all` produces the expected project and static site.
- All four IRs are emitted and schema-valid.
- Every factual fixture claim has a valid Source IR binding.
- Bradley-Terry model tests pass.
- The chapter remains readable with JavaScript disabled.
- The site works with network requests blocked except localhost.
- Browser tests pass at all required viewports.
- Accessibility release gate passes.
- Public build rights gate is tested in both pass and fail states.
- The audit summary accurately reports every check.
- README commands have been executed successfully.
- `PROGRESS.md` distinguishes complete, partial, blocked, skipped, and deferred work.
- No core path contains `TODO`, `pass`, fake data hidden as real extraction, or a catch-all exception that masks failure.

EXPECTED FINAL RESPONSE

When the implementation is finished, return a concise engineering report with:

1. architecture implemented;
2. major files created or changed;
3. exact demo command;
4. exact build and audit commands;
5. tests actually run and their results;
6. generated artifact paths;
7. rights behavior;
8. known limitations;
9. a checklist with complete, partial, blocked, and deferred items.

Begin by inspecting the repository and writing `PROGRESS.md`. Then execute the phases in order. Do not stop at planning. Implement and run the complete vertical slice.
```
