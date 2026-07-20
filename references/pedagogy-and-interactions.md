# Pedagogy and Interactions

## Learning sequence

A substantive chapter follows:

```text
orient
  -> predict
  -> observe
  -> manipulate
  -> explain
  -> retrieve
  -> transfer
```

The order may compress or repeat, but prediction and explanation should not both
be omitted from a substantial interaction.

- **Orient** establishes the question and prior knowledge.
- **Predict** commits the learner to an expectation.
- **Observe** provides an initial worked state or phenomenon.
- **Manipulate** changes a small set of meaningful variables.
- **Explain** names the mechanism, invariant, or trade-off.
- **Retrieve** checks memory without copying the answer.
- **Transfer** changes the context or boundary conditions.

## Measurable objectives

Use observable verbs: calculate, compare, predict, derive, trace, configure,
diagnose, justify, or explain. Each objective maps to at least one learning
activity and one form of evidence.

Prefer three to seven objectives for a substantive chapter. Split a chapter
when objectives describe unrelated concept clusters.

## Interaction Value Score

Score each candidate:

```text
score =
  concept_centrality        # 0..3
+ causal_manipulability     # 0..3
+ misconception_risk       # 0..2
+ feedback_immediacy       # 0..2
- implementation_risk      # 0..3
```

Default decision:

| Score | Decision |
| --- | --- |
| 8–10 | Build as a core lab |
| 5–7 | Build when the scope and oracle are clear |
| 3–4 | Use a micro-interaction or worked example |
| below 3 | Use static explanation or retrieval |

The score supports judgment; it does not replace it. For every candidate, state
what the interaction teaches beyond a strong worked example.

## Interaction selection

- Quantitative relation: calculator or linked plot.
- State transition, scheduling, or contention: stepper or simulator.
- Structural or spatial relation: explorable annotated diagram.
- Trade-off or configuration choice: comparison explorer.
- Algorithm or execution behavior: trace viewer or safe sandbox.
- Derivation: staged equation/proof reveal.
- Taxonomy or prerequisites: concept map or accessible sort.
- Misconception diagnosis: retrieval item with explanation and remediation.
- Evidence pattern: data explorer with provenance and uncertainty.

Read `interaction-catalog.md` for component-level contracts.

## Worked examples and retrieval

A worked example should:

- declare whether it is source, derived, illustrative, or external;
- show intermediate steps;
- preserve units and assumptions;
- expose a check by substitution, dimensions, limiting case, or test oracle;
- avoid pretending an invented example appears in the source.

Default retrieval set:

1. one concise recall item;
2. one explanation or misconception item;
3. one transfer item.

Give immediate explanation after commitment, including why a likely distractor
is wrong and where to review. Do not grade only right/wrong.

## Dynamic explanations

Generate explanations from the same validated model state as the view. Name:

- the changed input;
- direction and magnitude of the output change;
- responsible term, rule, state transition, or constraint;
- invariant, threshold, or feasibility boundary;
- one caveat when the learner might overgeneralize.

Avoid generic strings such as "Notice how the chart changes."

## Interaction authoring checklist

- A single learning goal is explicit.
- Inputs have labels, units, ranges, defaults, and error behavior.
- The initial state is informative.
- No more than three primary controls are visible initially.
- Presets correspond to valid states and stated learning reasons.
- Pointer-only gestures have keyboard alternatives.
- Every view consumes named model outputs.
- The model has example, boundary, property, and invalid-input tests.
- A complete static fallback uses a verified oracle.
- Reduced motion, screen reader, touch, and non-color behavior are specified.
- State stays local unless the user authorizes another boundary.

## Anti-patterns

- one slider per concept;
- animation without a prediction or causal explanation;
- a complex simulator with no deterministic seed or observable state;
- formula, plot, and prose using different conventions;
- a chart without a table or textual summary;
- controls whose presets violate their declared ranges;
- a code sandbox where a precomputed trace would teach the same concept;
- a tutor answering without source evidence;
- a polished lab that hides missing chapter content.
