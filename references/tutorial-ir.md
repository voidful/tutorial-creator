# Tutorial Intermediate Representations

The four IRs are persistent contracts for new tutorial projects. Validate each
artifact at the boundary where it is produced and before it is consumed. Reuse
valid existing artifacts for unchanged content. An existing tutorial can retain
an equivalent source map/content system; a focused edit is not an IR migration.
Create an Interaction IR only for a lab that will be implemented.

Normative schemas live in `assets/schemas/`.

## 1. Source IR

Source IR answers: **What does the source contain?**

Format: one JSON object per line in `ir/source.jsonl`.

Required properties include identity, source version, chapter and page
coordinates, section path, block type, structured content, bounding box,
extraction method, confidence, checksum, license scope, and review status.

Rules:

- keep records small enough for block-level provenance;
- do not store generated tutorial prose as source evidence;
- use a patch record for corrections;
- preserve raw asset checksums;
- make low confidence explicit;
- distinguish absence from extraction failure.

## 2. Learning IR

Learning IR answers: **How should this audience learn the material?**

Format: one JSON document in `ir/learning.json`.

It contains:

- audience and prerequisites;
- ordered chapters;
- measurable objectives;
- concepts and dependency edges;
- factual claims with Source IR IDs;
- worked examples and epistemic status;
- misconceptions;
- retrieval items and explanations;
- transfer tasks;
- interaction candidates with value scores;
- human-review items.

Every factual claim must reference one or more existing Source IR records.
Illustrative practice prompts may be source-free when clearly labeled, but an
answer explanation asserting source facts must have bindings.

Use epistemic status:

- `source`: directly supported;
- `derived`: logically or mathematically derived, with assumptions;
- `illustrative`: newly created for teaching;
- `external`: supplementary, separately cited and dated where needed.

## 3. Interaction IR

Interaction IR answers: **Which executable activity reveals the mechanism?**

Format: one JSON document per lab in `ir/interactions/`.

It contains:

- stable lab, chapter, concept, objective, and source IDs;
- learning goal and learner sequence;
- typed inputs with ranges, units, defaults, and UI control;
- presets and their learning purpose;
- one model definition and output contract;
- views that consume model outputs;
- deterministic feedback rules;
- prediction-before-reveal behavior;
- accessibility, fallback, loading, and telemetry policies;
- example, boundary, property, and invalid-input tests.

Cross-field checks are required in addition to JSON Schema:

- referenced concept, objective, source, input, and output IDs exist;
- defaults and presets are valid model inputs;
- view output IDs are produced by the model;
- fallback values match a deterministic oracle;
- each declared property test has an executable implementation in the product;
- static fallback agrees with the default or named preset.

## 4. Design IR

Design IR answers: **How do page roles render consistently?**

Format: one JSON document in `ir/design.json`.

It contains:

- a selected learning macrostructure and optional chapter-specific structures;
- a seven-axis structural fingerprint;
- semantic color and surface tokens;
- typography and spacing scales;
- orientation, reading, and instrument modes;
- page-role to layout-family mapping;
- density budgets;
- component states;
- motion and reduced-motion behavior;
- accessibility constraints;
- prohibited visual patterns.

Compile Design IR into CSS custom properties and component policy. Do not treat
it as an inspiration mood board or scatter raw values through components.

The learning structure is not a visual theme. Keep book-level tokens consistent
while allowing a chapter to change structure when its assessed cognitive task
changes. When a supplied reference informed the system, record only the
transformed principles and rejected clone-specific details in `reference_dna`.

## 5. Boundary validation

Recommended order:

```text
rights manifest
  -> Source IR schema and extraction review
  -> Learning IR schema and source bindings
  -> Interaction IR schema, cross references, and model tests
  -> Design IR schema and token compilation
  -> content provenance audit
  -> static build and browser audits
```

An error should identify the artifact, JSON path, expected value, actual value,
and suggested next action. Do not catch a boundary failure and continue with
empty generated content.

## 6. Dependency graph

Record dependencies from source checksums through generated artifacts. A useful
edge set is:

```text
source-block -> claim
source-block -> worked-example
source-block -> interaction-model
objective -> retrieval-item
concept -> interaction
interaction -> chapter-route
design-token -> component-family
chapter-route -> search-index-entry
```

When source content changes, rebuild the affected closure while preserving
unrelated IDs and authored content.

## 7. Human review

Human review items include:

- equation or symbol uncertainty;
- source conflicts;
- translation terminology;
- low-confidence OCR;
- unverified figure rights;
- derived assumptions;
- model convention choices;
- accessibility behavior that automated tools cannot establish.

Every item has an owner or unresolved state. Public release must not silently
discard unresolved release-gating items.

## 8. Versioning

All artifacts declare `schema_version`. Breaking structural changes require a
new schema version and a documented migration. Source version and schema version
are separate: a new edition may use the same schema.
