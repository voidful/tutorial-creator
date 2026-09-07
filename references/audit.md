# Audit Mode

An audit-only request is read-only. Inspect the source manifests, IRs or
equivalent source maps, content, model code, fallback, rendered site, and tests
within the requested scope. If the user asks to audit and fix, use findings to
implement and verify those fixes; the mode name does not cancel that request.

## Finding contract

For every actionable finding report:

- **Gate:** the named contract or anti-pattern.
- **Evidence:** exact file/line, route/state, source ID, command output, or
  screenshot condition.
- **Severity:** `critical`, `major`, or `minor`.
- **Why it matters:** learner, trust, rights, or maintenance consequence.
- **Fix:** one concrete correction, not a vague redesign request.

Group by severity and finish with counts. Separate confirmed defects from
untested or unavailable surfaces.

## Severity

- **Critical:** public-rights violation; factual claim without support;
  equation/model/fallback disagreement; inaccessible core task; core content
  absent without JavaScript; build or offline promise broken.
- **Major:** learning structure does not match objectives; ornamental or
  duplicated model interaction; misleading progress; significant responsive or
  navigation failure; Design IR drift.
- **Minor:** local hierarchy, density, wording, source-marker, or polish issue
  that does not block learning or trust.

## Audit order

1. Rights, source identity, asset exceptions, and public/private scope.
2. Source IR quality, confidence, and claim/equation/figure/code bindings.
3. Objectives, prerequisites, macrostructure fit, misconceptions, retrieval,
   and transfer.
4. Interaction value, one-model ownership, valid states, tests, explanation,
   and static fallback.
5. Design IR consistency, structural fingerprint, reading density, and
   anti-template patterns.
6. Keyboard, touch, focus, chart alternatives, reduced motion, zoom, and
   representative viewports.
7. Production build, links, no-JavaScript, offline, bundle loading, and console.

Use the applicable gates in `quality-gates.md` and `tutorial-slop-test.md`.
A missing bundle-specific IR is not itself a defect in a site with equivalent
traceability. A successful page load is not
evidence that the lab works. A screenshot is not evidence that the model is
correct. Schema validity is not evidence that a source equation was extracted
faithfully.

## Structure drift

If Design IR names a learning structure or fingerprint, verify the delivered
chapter actually follows it. A `systems-map` declaration paired with a linear
card sequence is a major finding: **declared structure does not ship**.

Across one book, tokens and interaction chrome should remain consistent. Across
chapters with categorically different objectives, identical structural
fingerprints require justification; otherwise flag **universal chapter
template**.

## Final line

```text
N critical · M major · K minor · U untested/unavailable
```
