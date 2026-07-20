# Interaction Catalog

Use this reference to choose, specify, and review interactive components. Select an interaction based on the learner's cognitive operation. Do not select it based only on visual novelty.

## 1. The interaction loop

Every substantial component should support this sequence:

1. **Predict**: the learner states or considers an expected result.
2. **Manipulate**: the learner changes a small set of meaningful variables or states.
3. **Observe**: the component exposes a visible consequence.
4. **Explain**: the interface names the causal relation, invariant, or trade-off.
5. **Transfer**: the learner applies the idea to a different case.

A component may compress this loop, but it should not omit both prediction and explanation.

## 2. Candidate scoring

Score a candidate from 0 to 2 on each positive criterion and subtract implementation cost:

```text
priority =
  manipulability
+ causal_or_state_visibility
+ misconception_value
+ assessment_value
- implementation_cost
```

Default interpretation:

- `0`: absent.
- `1`: useful but not central.
- `2`: central to understanding.
- Implementation cost: `0` for trivial, `1` for moderate, `2` for high.

Implement candidates with a final score of at least 4 unless the user explicitly prioritizes another component.

## 3. Component types

### 3.1 Calculator or linked plot

Use when a concept has a parameterized quantitative relation.

Required elements:

- Explicit units.
- Informative defaults and presets.
- A formula or model statement.
- A numeric result and at least one structural visualization when useful.
- Boundary and invalid-state handling.
- Deterministic test vectors.

Good learning questions:

- Which term dominates?
- Where is the threshold?
- Which parameter changes the slope?
- What remains unchanged?

Avoid using a calculator when the learner only substitutes one number once. A worked example is enough in that case.

### 3.2 Simulator or state machine

Use when order, dependency, latency, resource contention, stochastic behavior, or policy changes matter.

Required elements:

- Start, pause, step, reset, and speed controls when time is animated.
- A static final-state view for reduced-motion users.
- Visible state and transition rules.
- A deterministic seed for stochastic examples.
- Summary metrics tied to the learning objective.

Good learning questions:

- Why did this state occur?
- Which dependency caused the idle period?
- How does another policy alter the trajectory?

Do not animate merely to make a chart move.

### 3.3 Stepper or process animation

Use when the process has a small, meaningful sequence of stages.

Required elements:

- Named steps.
- Back and forward controls.
- A textual description of each state.
- Highlighted changes from the previous state.
- A final synthesis view.

Prefer a stepper over free-running animation when the learner must inspect intermediate states.

### 3.4 Explorable annotated diagram

Use for spatial, structural, architectural, geometric, or compositional relations.

Required elements:

- Keyboard-reachable regions.
- Text labels that do not depend on hover.
- A synchronized explanation panel.
- Layer or detail toggles only when they answer distinct questions.
- A static image and caption fallback.

Good learning questions:

- Which component owns this state?
- What changes when this edge is removed?
- Where does information flow?

### 3.5 Comparison or configuration explorer

Use for trade-offs, design choices, strategy selection, or multidimensional configurations.

Required elements:

- A small set of scenarios or presets.
- Comparable metrics with the same units and scale.
- Constraint violations and feasibility checks.
- A plain-language recommendation rule.
- A caveat that the recommendation applies to the modeled assumptions.

Good learning questions:

- Which constraint becomes active first?
- Why is one strategy better in this regime but not another?

### 3.6 Code trace or safe sandbox

Use when understanding requires observing execution, data flow, intermediate values, or implementation choices.

Required elements:

- A minimal example.
- Step or breakpoint controls for a trace.
- Visible inputs, outputs, and relevant state.
- Execution limits and a reset action.
- A safe environment with no secret access or unrestricted network access.
- A non-executable code listing fallback.

Use an in-browser runtime only when actual execution materially improves learning. A precomputed trace is often smaller and more reliable.

### 3.7 Staged derivation or proof reveal

Use for equations, proofs, and transformations in which the reason for each step matters.

Required elements:

- One transformation per step.
- The rule, identity, or assumption used.
- Highlighted changed terms.
- A branch for common incorrect transformations when useful.
- A final check by substitution, dimensions, or limiting cases.

Do not hide all intermediate algebra behind a single "show solution" control.

### 3.8 Concept map or card sort

Use for taxonomies, hierarchies, prerequisite structure, and distinctions among related concepts.

Required elements:

- Clear relation labels.
- A keyboard-accessible alternative to dragging.
- Immediate feedback that explains the relation.
- A compact final map for review.

A concept map is not a substitute for explaining causal relationships.

### 3.9 Quiz with remediation

Use for retrieval practice, misconception diagnosis, and transfer assessment.

Required elements:

- Immediate explanation after commitment.
- Explanation for the correct answer and likely distractors.
- A source reference.
- A targeted remediation link.
- A retry or spaced review mechanism when useful.

Prefer two or three high-quality checks per chapter over many shallow questions.

### 3.10 Data explorer

Use when the evidence is a dataset rather than a single illustrative chart.

Required elements:

- Provenance and collection conditions.
- Default filters that reveal a meaningful pattern.
- Units, uncertainty, and sample size where applicable.
- A table or downloadable summary for accessibility.
- Stable test fixtures for data transformations.

Do not imply causality from a filtered observational pattern unless the source supports it.

## 4. Widget specification contract

Every substantial widget should define:

```yaml
id: ch02-example-widget
concept_id: ch02-example-concept
learning_goal: "The learner can explain why ..."
source_refs:
  - book-pdf:p42-p45
assumptions:
  - "Latency is ignored."
controls:
  - id: batch-size
    label: "Batch size"
    unit: "examples"
    type: range
    min: 1
    max: 64
    default: 8
observables:
  - id: memory
    label: "Estimated memory"
    unit: "GB"
predict_prompt: "Which component will dominate as batch size doubles?"
explanation_rule: "Describe the term whose rate of change is largest."
presets:
  - id: baseline
    label: "Baseline"
reset_behavior: "Restore baseline and clear prediction."
serialization_behavior: "Store state in the URL query string."
test_cases:
  - name: baseline
    inputs:
      batch-size: 8
    expected:
      memory: 42.0
    tolerance: 0.01
accessibility_notes:
  - "The stacked chart also has a text table."
```

## 5. Control design rules

- Show no more than three primary controls initially.
- Give every control a visible label, unit, valid range, and current value.
- Use domain-relevant presets.
- Provide reset behavior.
- Preserve a valid state or explain why a state is invalid.
- Do not encode meaning by color alone.
- Make pointer-only gestures optional.
- Avoid sliders for values that require precise entry unless a numeric input is also available.
- Announce important dynamic updates to assistive technology without creating excessive chatter.

## 6. Explanation rules

A dynamic explanation should be generated from the same state as the visualization. It should name:

- The changed variable.
- The direction and scale of the observed change.
- The mechanism or equation term responsible.
- Any active constraint or threshold.
- One caveat or assumption when interpretation could overgeneralize.

Avoid generic feedback such as "Notice how the graph changes."

## 7. Testing rules

For each widget:

- Unit-test the domain model separately from rendering.
- Include a baseline, a boundary case, and a misconception-revealing case.
- Check unit conversions.
- Check reset and preset behavior.
- Check keyboard operation.
- Check text alternatives.
- Check reduced-motion behavior for animation.
- Check that the static fallback agrees with the interactive default.
- Test serialized state when shareable configurations are supported.
