# Case Studies

These cases demonstrate reusable contracts. They are not claims that the
companion widgets are implemented in this skill bundle.

## 1. Bradley-Terry Preference Explorer

Purpose: reveal why pairwise probability depends on reward difference rather
than absolute reward level.

Model:

```text
delta = reward_winner - reward_loser
p = sigmoid(delta / temperature)
```

Required observations:

```text
f(0, 0, 1) = 0.5
f(2, 0, 1) ≈ 0.8807970779
f(a + c, b + c, t) = f(a, b, t)
f(a, b, t) + f(b, a, t) = 1
```

Views: substituted equation, numeric outputs, sigmoid curve with data table,
original/swapped comparison, and deterministic explanation.

Learning sequence: predict a common-shift result, manipulate rewards, observe
probability, run the invariance comparison, write a local explanation, and view
the canonical explanation.

Contract: `examples/bradley-terry.interaction.json`.

## 2. Ultra-Scale Memory Calculator

Purpose: expose which states dominate per-GPU training memory and which
parallelism strategy may partition each state.

Inputs:

- model parameters and precision;
- weights, gradients, optimizer state assumptions;
- activations and sequence/batch shape;
- recomputation;
- DP, TP, PP, CP;
- ZeRO stage.

Outputs:

- each memory term in consistent units;
- total and per-GPU memory;
- treemap or stacked view;
- capacity and feasibility;
- bottleneck and active-constraint explanation.

The formula inventory is source-bound. Each partition rule declares eligible
states and assumptions. One domain model drives formula, table, treemap, and
explanation.

Properties:

```text
total = sum(memory terms)
each term >= 0
partitioning applies only to eligible states
unit conversions are consistent
presets are reproducible
```

## 3. Agent KV-Cache Context Designer

Purpose: show how prompt structure changes reusable prefix length, prefill work,
latency, and cost.

Learner actions:

- reorder prompt blocks;
- mark blocks stable or dynamic;
- inspect the cache boundary;
- compare reusable prefix length;
- inject a timestamp or user-specific field;
- observe invalidation.

Outputs:

- reusable and non-reusable token counts;
- prefill estimate;
- cache-hit boundary;
- relative cost/latency under declared assumptions;
- deterministic explanation naming the first invalidating block.

Dragging has button/keyboard alternatives. Estimates are labeled derived, with
provider/model assumptions visible.

## 4. Pipeline Parallelism Schedule

Purpose: connect a schedule policy to bubbles, dependency, and utilization.

Use a stepper or deterministic simulator with named microbatches and stages.
Expose dependency edges, active/idle periods, bubble fraction, and final summary.
Reduced motion uses step controls and a static schedule table.

Property checks include conservation of microbatches, no execution before
dependencies, and metric agreement with the visible schedule.

## 5. Evaluation Noise Explorer

Purpose: distinguish observed benchmark differences from uncertainty and sample
size effects.

Show the sample and uncertainty assumptions, not only point estimates. Provide a
table alternative and avoid claiming causality or significance the source does
not support.

## 6. Tool-Calling Trace

Purpose: let a learner inspect planning, tool arguments, observations, state
updates, and failure recovery.

Use a precomputed safe trace unless real execution is essential. Never expose
secrets or execute untrusted tool calls. A transfer task asks the learner to
diagnose a changed failure mode.

## Review questions for any case

1. What exact prediction can the learner make?
2. Which state can they manipulate?
3. What mechanism becomes visible?
4. Which misconception does feedback diagnose?
5. What is the deterministic oracle?
6. What works without JavaScript?
7. Which source IDs and rights support the model and assets?
