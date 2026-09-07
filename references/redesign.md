# Redesign Mode

Redesign changes the learning, interaction, and visual structure while
preserving evidence and working product boundaries. Scope comes from the user's
request, including any authorized route or framework changes.

## Preserve by default

- Source files, Source IR records, stable source IDs, checksums, and review
  history.
- Factual claim intent and citations; correct errors rather than restyling them.
- Existing routes, URLs, component ownership, data flow, auth, forms,
  integrations, analytics, and tested model logic.
- Brand assets and established semantic tokens when the user did not ask for a
  rebrand.
- Learner data and accessibility behavior that already works.

Preserve authored copy unless the requested change includes rewriting it.
Treat PDFs, docs, transcripts, and external references as evidence/briefs, not paste-ready copy,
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
2. Identify the affected files and any route/data consequences. Explain larger
   changes before editing. Requested refactoring can replace version-controlled
   components and regenerate output without a separate deletion approval.
   Confirm before unrelated route removal or loss of user data when the current
   authorization does not cover it.
3. Identify authored/generated boundaries and user changes.
4. Run current focused checks to establish a baseline when practical.

For a single component, keep the chapter macrostructure. Redesign its model/view
contract and all relevant states; do not apply whole-site machinery.

For one chapter, keep book-level tokens/navigation unless their change is part
of the brief. Select a new chapter structure and fingerprint only when the
learning organization needs to change.

For a multi-route tutorial, Design IR is the source of truth. Lock shared
typography, color, spacing, source markers, control chrome, motion, and route
roles first. Chapters may vary structurally by cognitive task, not by arbitrary
theme rotation.

## Flow

### 1. Diagnose the current structure

For a structural redesign, name the current macrostructure and seven-axis
fingerprint. For a component fix, diagnose its local behavior. Identify the
specific mismatch: e.g. a systems chapter rendered as a continuous essay, or a
proof chapter interrupted by unrelated sliders.

### 2. Choose the replacement

For a structural change, select a structure from `learning-structures.md`.
Explain what the learner can now do that the old structure obscured. If using
a studied reference, carry forward the applicable design principles and record
their provenance/blind spots; this analysis is not a separate approval stage.

### 3. Update IR before surface code

Update affected Learning, Interaction, and Design IR contracts (or the existing
project's equivalents) before implementing changed behavior. Reuse unchanged
contracts. Do not change Source IR to make the redesign easier.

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

Report what changed and its evidence. For a structural redesign this includes:

- old and new macrostructure/fingerprint;
- files and IR contracts changed;
- any removed content or behavior and why, when applicable;
- preserved routes, evidence, and logic;
- tests and rendered states actually checked;
- any correctness, rights, or review issue kept separate from the redesign.
