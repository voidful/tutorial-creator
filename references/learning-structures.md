# Learning Structures

Pick a learning macrostructure for a new or structurally redesigned chapter
before writing its page code. Reuse the chapter structure for local component
or copy edits. The structure should match what the learner must do; it is not a
theme, framework, or chapter skin.

## Structural fingerprint

Record one choice for each axis in Design IR:

1. **Learner posture:** read, predict, manipulate, diagnose, compare, construct,
   or navigate.
2. **Concept flow:** linear ladder, branching decision, spatial map, cyclic
   process, evidence inquiry, or indexed reference.
3. **Evidence placement:** inline claims, marginal source ledger, synchronized
   evidence pane, case dossier, or end-of-section notes.
4. **Interaction placement:** embedded at first uncertainty, persistent
   workbench, checkpoint lab, comparison rail, or none.
5. **Assessment rhythm:** frequent retrieval, end-of-concept check, cumulative
   case, diagnosis loop, or self-explanation journal.
6. **Navigation model:** chapter sequence, concept graph, task path, map, index,
   or scenario branches.
7. **Visual composition:** continuous reading, split evidence, wide instrument,
   spatial canvas, tabular reference, or alternating case/proof.

The fingerprint must be coherent. A field guide with an index navigation model
and frequent diagnostic keys makes sense; an indexed reference that forces a
linear next-button journey does not.

## Macrostructures

### 1. Concept Ladder

**Use when:** a small set of abstractions builds cumulatively, especially
mathematics, algorithms, and technical foundations.

```text
question → intuition → formal statement → worked example
         → mechanism lab → retrieval → transfer
```

The lab appears at the first point where changing a variable makes the formal
relation visible. Do not use the ladder merely because the source has numbered
sections.

### 2. Proof Studio

**Use when:** the learner must justify a result, follow a derivation, or learn
which assumptions make a claim valid.

```text
conjecture → assumptions → staged transformations → check
           → tempting wrong step → counterexample → new proof
```

Keep one transformation per step and name the rule. The interactive element is
a derivation/checking instrument, not a decorative formula reveal.

### 3. Systems Map

**Use when:** components, ownership, topology, constraints, or information flow
matter more than narrative order.

```text
whole-system question → spatial map → component lenses
                      → flow trace → failure injection → synthesis
```

Provide a linear text/table equivalent. Use stable node and edge IDs so source
evidence, diagram state, and explanations stay synchronized.

### 4. Workflow Debugger

**Use when:** order, state transitions, operational decisions, scheduling, or
failure recovery drive understanding.

```text
target outcome → observable trace → decision points
               → step/rewind → inject failure → postmortem → retry
```

The learner should diagnose before seeing the canonical explanation. Animation
alone is insufficient; every state and transition needs a textual account.

### 5. Comparative Studio

**Use when:** the source teaches trade-offs, alternatives, configurations,
policies, or competing interpretations.

```text
decision → criteria → normalize assumptions → side-by-side evidence
         → configuration explorer → boundary cases → justified choice
```

Use the same units and scales across scenarios. Recommendations must state the
modeled assumptions and active constraint.

### 6. Data Investigation

**Use when:** the learner must form, test, and qualify a claim from data.

```text
question → provenance and collection → initial prediction → evidence view
         → filter/transform → uncertainty → claim boundary → replication
```

Do not imply causality or certainty beyond the source. Tables, sample size,
missingness, uncertainty, and transformation tests are part of the lesson.

### 7. Field Guide

**Use when:** material is diagnostic, taxonomic, lookup-heavy, or used during a
real task rather than read once front to back.

```text
orientation → index/key → pattern entries → diagnostic branch
            → worked identifications → edge cases → quick reference
```

Search, stable anchors, synonyms, and cross-links are primary navigation. Do not
force every entry into equal cards; entry density should follow information need.

### 8. Case Dossier

**Use when:** chronology, evidence, judgment, and consequences matter—history,
policy, ethics, incident reports, design cases, or clinical-style reasoning.

```text
case question → known evidence → timeline or viewpoints → decision point
              → learner judgment → consequences → counterfactual → reflection
```

Separate what participants knew at the decision point from hindsight. Never
invent testimony, metrics, or motives to make the case feel complete.

## Selection matrix

| Learner job | First choice | Strong alternate |
| --- | --- | --- |
| Calculate or build an abstraction | Concept Ladder | Proof Studio |
| Justify or derive | Proof Studio | Concept Ladder |
| Trace architecture or ownership | Systems Map | Workflow Debugger |
| Diagnose state or failure | Workflow Debugger | Case Dossier |
| Choose among configurations | Comparative Studio | Data Investigation |
| Interpret evidence | Data Investigation | Case Dossier |
| Identify patterns during practice | Field Guide | Systems Map |
| Judge a decision in context | Case Dossier | Comparative Studio |

If two structures fit, choose the one aligned with the chapter's assessed
objective. If they support different objectives, combine at most two and name
the primary one. Do not build a catalogue of every pattern into one chapter.

## Book-level consistency and chapter-level variety

Design IR locks book-level typography, color, spacing, source markers,
interaction chrome, and navigation voice. A chapter may select a different
learning structure only when its cognitive task changes. Record that exception
in `chapter_structures` rather than inventing a new theme.

For a multi-chapter book, check adjacent chapters. If they use identical
fingerprints despite different objectives, explain why or revise one. If they
use different tokens despite the same product identity, consolidate them.

## Anti-patterns

- **The universal chapter:** objectives → summary cards → one slider → quiz,
  regardless of content.
- **The card wall:** every paragraph, definition, and citation gets a rounded
  container of equal visual weight.
- **The lab appendix:** all interactions are parked at chapter end, long after
  the uncertainty they should resolve.
- **The decorative concept map:** nodes have no typed relation, source binding,
  keyboard path, or role in navigation.
- **The progress theatre:** badges, streaks, and completion rings replace
  retrieval or transfer evidence.
- **The false workbench:** controls change pixels but do not expose a model,
  invariant, threshold, causal relation, or misconception.
- **The cloned reference:** copied page rhythm, illustrations, prose, or visual
  signature instead of an extracted and transformed structural principle.
