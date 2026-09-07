# Tutorial Slop Test

Use these gates for a new tutorial, substantial redesign, or release review.
For a focused edit, inspect affected gates without rescoring the whole product.
A gate passes only with observable evidence; absence of testing is `untested`,
not pass. Mark a gate `not-applicable` when the requested product excludes it
(for example, model checks for a chapter with no lab).

## Pre-emit critique

Score each axis 1–5 and cite one artifact or test:

- **Grounding:** claims, equations, figures, and models trace to evidence.
- **Learning:** objectives, activities, retrieval, and transfer align.
- **Mechanism:** interactions reveal a real variable, state, invariant, or
  decision using one model.
- **Structure:** the macrostructure fits the cognitive task and is present in
  the rendered result.
- **Access:** static core, keyboard, touch, screen reader, reduced motion,
  responsive, and offline promises hold.
- **Restraint:** no fabricated proof, ornamental widgets, card wall, or feature
  creep.

For the reviewed scope, a score below 3 calls for a concrete correction or an
explicit unresolved issue. Recheck the affected axis after the correction;
do not loop on cosmetic self-scoring. Record scores in `reports/qa.json` or the
existing report with evidence. Scores organize critique; they are not measured
learner outcomes.

## A. Evidence and rights

1. Intended visibility and rights status are explicit; unknown is not public.
2. Every released factual claim references an existing Source IR record or
   the existing project's equivalent source mapping.
3. Equations, figures, tables, code, captions, units, and page labels were
   compared with source evidence.
4. Derived, illustrative, and external material is labeled and does not pose as
   a quote or source example.
5. No metric, citation, quote, learner outcome, testimonial, or coverage number
   was invented to fill a layout.
6. Unresolved confidence or asset-rights issues remain visible and block the
   appropriate build.

## B. Learning design

7. Objectives use observable verbs and map to learning evidence.
8. The named learning macrostructure matches the primary cognitive task.
9. The rendered chapter matches its declared seven-axis fingerprint.
10. The content is not the universal chapter template or a wall of equal cards.
11. A worked example shows steps, assumptions, units, and a check.
12. Misconceptions receive causal explanation and targeted remediation.
13. Retrieval includes explanation or transfer, not only recognition.
14. Progress represents actual learner action, not decorative completion
    theatre.

## C. Interaction integrity

15. Each substantial interaction states what it teaches beyond a worked
    example and meets the selected value threshold.
16. Inputs show labels, units, valid ranges, defaults, errors, presets, and reset
    behavior where applicable.
17. Formula, result, visualization, table, explanation, test, and fallback use
    one domain model.
18. Baseline, boundary, misconception, property, and invalid-input behavior are
    tested as applicable.
19. The interaction elicits prediction or commitment and explains the observed
    mechanism.
20. The static fallback contains a complete, oracle-checked learning example.
21. Motion is not required to access state or explanation.

## D. Structure and visual system

22. Design IR locks semantic colors, typography, spacing, states, and page roles;
    components do not improvise one-off values.
23. Orientation, reading, and instrument surfaces have distinct density and
    roles without becoming unrelated themes.
24. Source markers are quiet but discoverable; review mode does not alter the
    underlying claim.
25. Reading pages are not dashboard grids, and every paragraph is not wrapped
    in a card.
26. Reference DNA was transformed; proprietary copy, assets, exercises, and
    pixel composition were not cloned.

## E. Responsive, accessible, static, offline

27. 320, 375, 414, 768, 1280, and 1440 px have no unexpected horizontal
    overflow; long headings and math do not break the viewport.
28. Clickable labels remain readable; layouts reflow instead of shrinking touch
    targets or forcing hover-only behavior.
29. Keyboard focus is visible and every pointer action has a keyboard path.
30. Controls have visible/programmatic labels; charts have text summaries and
    data tables; meaning is not color-only.
31. Reduced motion preserves every state and explanation.
32. With JavaScript disabled, navigation and all core learning content remain.
33. With non-local network blocked, promised offline navigation, content,
    assets, search, and fallbacks work.
34. Production pages have valid landmarks, heading hierarchy, links, anchors,
    and no serious/critical automated accessibility violations.

## Release rule

Do not call the released scope complete with a failed rights, source-fidelity,
model-correctness, static-core, accessibility, or technical-integrity gate.
Report partial scope plainly and enumerate untested gates.
