# Redesign Mode

Redesign changes the learning, interaction, and visual structure while
preserving evidence and working product boundaries. It is not permission to
replace the source, rewrite facts, delete routes, or rebuild the framework.

## Preserve by default

- Source files, Source IR records, stable source IDs, checksums, and review
  history.
- Factual claim intent and citations; correct errors rather than restyling them.
- Existing routes, URLs, component ownership, data flow, auth, forms,
  integrations, analytics, and tested model logic.
- Brand assets and established semantic tokens when the user did not ask for a
  rebrand.
- Learner data and accessibility behavior that already works.

Preserve exact UI copy when it is authored product copy. Treat PDFs, docs,
transcripts, and external references as evidence/briefs, not paste-ready copy,
unless verbatim use was explicitly requested and rights allow it.

## Replace when needed

- A learning macrostructure that does not match the objectives.
- Content order, evidence placement, lab placement, assessment rhythm, and
  navigation model.
- Ornamental widgets, duplicated formulas, generic cards, dashboard density,
  hidden fallbacks, or misleading progress.
- Visual composition and component voice within the locked book-level design
  system.

## Scope safety

Before editing:

1. Determine whether the target is one component, one chapter, or a multi-route
   tutorial.
2. List expected modified and created files. List deletions separately; obtain
   explicit approval before deleting production files or route trees.
3. Identify authored/generated boundaries and user changes.
4. Run current focused checks to establish a baseline when practical.

For a single component, keep the chapter macrostructure. Redesign its model/view
contract and all relevant states; do not apply whole-site machinery.

For one chapter, keep book-level tokens/navigation but select a new chapter
structure and fingerprint.

For a multi-route tutorial, Design IR is the source of truth. Lock shared
typography, color, spacing, source markers, control chrome, motion, and route
roles first. Chapters may vary structurally by cognitive task, not by arbitrary
theme rotation.

## Flow

### 1. Diagnose the current structure

Name the current macrostructure and seven-axis fingerprint. Identify the
specific mismatch: e.g. a systems chapter rendered as a continuous essay, or a
proof chapter interrupted by unrelated sliders.

### 2. Choose the replacement

Select a structure from `learning-structures.md`. Explain what the learner can
now do that the old structure obscured. If using a studied reference, carry
forward only the approved tutorial DNA and record its provenance/blind spots.

### 3. Update IR before surface code

Update Learning IR ordering/activities, Interaction IR contracts, and Design IR
structure/fingerprint before implementing the view. Do not change Source IR to
make the redesign easier.

If a factual or model defect is discovered, fix it as a separately described
correctness change with tests and review evidence.

### 4. Implement within boundaries

Prefer in-place changes or additive components wired into existing routes.
Retain semantic tokens; add missing roles centrally. Keep one model for linked
views and a complete static fallback.

### 5. Compare outcomes

Verify:

- source and claim coverage did not regress;
- stable routes and unrelated IDs did not churn;
- the new structure actually ships;
- objectives map to activities and assessment;
- model/fallback oracles still agree;
- responsive, keyboard, no-JavaScript, and offline behavior remain intact.

## Handoff

Report:

- old and new macrostructure/fingerprint;
- files and IR contracts changed;
- one thing removed and why;
- preserved routes, evidence, and logic;
- tests and rendered states actually checked;
- any correctness, rights, or review issue kept separate from the redesign.
