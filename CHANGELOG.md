# Changelog

All notable changes to this skill bundle are documented here.

## Unreleased

### Added

- Deliveries now include a decision list: numbered choices the user did not
  specify, lettered alternatives, most influential first. A reply such as
  "1b, 3a" changes only those items.

## 0.3.0 - 2026-09-07

### Changed

- Shortened the skill's discovery description and moved the full build workflow
  into an optional mode reference.
- Distinguished focused edits, new tutorials, analysis-only requests, and
  combined audit-and-fix tasks. Representative slices no longer imply early
  completion of a larger assignment.
- Replaced blanket approval and "prefer the stricter requirement" wording with
  scope-aware guidance that respects user intent and existing authorization.
- Made checks depend on changed behavior; retained release gates for new
  tutorials and release reviews. Aligned the documented viewport matrix.
- Clarified that source ingestion restrictions do not prohibit authorized
  project builds/tests or browser inspection of supplied local/private sites.
- Kept existing source-map projects usable without a forced IR migration and
  made Interaction IR conditional on a warranted lab.
- Reworked the README around installation, task examples, actual bundle
  capabilities, verification limits, and dated primary references.
- Updated manual Codex installation paths to the current documented
  `.agents/skills` locations.
- Removed the health check's arbitrary minimum description length and required
  keyword list. Kept nonempty/maximum-length validation and separated bundle
  version metadata from the health-report format version.

### Compatibility and evidence

- All six IR schemas and their fixture data retain their existing versions.
- This is an instruction and documentation revision informed by Eric
  Provencher's GPT-6 Astra article and OpenAI's model guidance; see the README
  for source links. No model-performance or learner-outcome benchmark is claimed.
- The companion compiler, production tutorial, and deployment remain separate
  implementation work.

## 0.2.0 - 2026-08-19

### Added

- Hallmark-inspired `build`, `study`, `audit`, and `redesign` mode router.
- Eight learning macrostructures and a seven-axis structural fingerprint.
- Tutorial-DNA study protocol that transfers principles without cloning pixels,
  proprietary content, exercises, or brand signatures.
- Read-only audit and non-destructive redesign contracts.
- A 34-gate tutorial slop test plus a six-axis evidence-backed pre-emit critique.
- Design IR fields for learning structure, chapter structure, fingerprints, and
  optional reference-DNA provenance.
- Deterministic health checks for mode routing and Design/Learning IR chapter
  consistency.

### Changed

- Refactored `SKILL.md` into a concise mode router and shared disciplines with
  progressive reference loading.
- Expanded responsive verification to 320, 375, 414, 768, 1280, and 1440 CSS
  pixels.
- Kept visual tokens consistent across a book while allowing chapter-level
  structural variation when the assessed cognitive task changes.

### Reference boundary

- Hallmark informed the verbs, structure-before-surface method, study boundary,
  and anti-template validation. Its theme catalog, brand, website, and visual
  assets are not copied into Tutorial Creator.

## 0.1.0 - 2026-07-20

### Added

- Evidence-constrained tutorial compiler contract in `SKILL.md`.
- Four persistent IR architecture with six Draft 2020-12 JSON Schemas.
- Rights-first book and rights manifests with safe unresolved defaults.
- Source, Learning, Interaction, and Design IR examples.
- Bradley-Terry parameter explorer contract and deterministic oracles.
- Orientation, reading, and instrument design modes.
- References for ingestion, pedagogy, design, verification, licensing, security,
  and case studies.
- Dependency-free skill health, tutorial-manifest, and static-site validators.
- Passing local fixtures for strict manifest and offline static-site validation.
- Traditional Chinese implementation plan and task-specific usage prompts.
- Production companion-toolchain implementation prompt.

### Corrected

- Kept the common-shift UI preset inside its declared `[-8, 8]` reward input
  range. The `+100` comparison remains in the static explanatory example where
  it demonstrates invariance without violating the control contract.

### Scope

- This release is the reusable skill/specification bundle. The Python CLI,
  synthetic PDF pipeline, Astro tutorial, React lab, and production deployment
  remain companion implementation work.
