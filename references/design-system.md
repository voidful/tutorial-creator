# Design System

## Principle

The tutorial combines a publication, a laboratory, and an assessment system.
The visual system must support long-form reading and precise manipulation without
turning every section into a card or dashboard.

Design IR is normative. Compile its semantic tokens into CSS custom properties
and component policies.

Select the learning macrostructure and structural fingerprint first. The three
visual modes below describe how roles look; they do not force every source into
the same chapter rhythm. A proof studio and a systems map may share typography,
color, controls, and source markers while composing content differently.

## Orientation mode

Use for the home page and chapter opener:

- generous negative space;
- a short thesis;
- one formula, diagram, or visual anchor;
- one restrained accent hue;
- sparse editorial or minimal-zine composition;
- chapter path, audience, prerequisites, and estimated effort.

Avoid commercial hero layouts, testimonial patterns, CTA clutter, decorative
gradients, and a wall of interchangeable chapter cards.

## Reading mode

Use for prose, equations, figures, code, references, and exercises:

- main line length around 60–72 characters;
- stable heading hierarchy;
- an 8-point spacing rhythm;
- wide breakouts for figures, equations, tables, and labs;
- captions adjacent to assets;
- quiet but visible source markers;
- body content pre-rendered as semantic HTML;
- clear previous/next, in-page ToC, glossary, and remediation links.

Typography should preserve source scripts and mathematical symbols. Use a
system stack or properly licensed bundled fonts. Do not copy fonts from the host.

## Instrument mode

Use for labs:

- neutral scientific-instrument styling;
- visible labels, units, valid ranges, defaults, errors, and reset behavior;
- aligned numeric readouts with text explanations;
- chart table or equivalent non-visual representation;
- a small number of primary controls;
- advanced controls behind progressive disclosure;
- explicit prediction, observation, explanation, and transfer states.

Avoid glassmorphism, thick shadows, excessive rounded panels, dashboard grids,
and animation that competes with reading.

## Semantic token families

Use intent names, not raw visual descriptions:

```text
--surface-page
--surface-reading
--surface-instrument
--surface-emphasis
--text-primary
--text-secondary
--text-inverse
--accent-active
--accent-muted
--border-subtle
--border-strong
--status-success
--status-warning
--status-danger
--focus-ring
```

Design IR also defines typography roles, spacing scale, maximum reading width,
breakout width, touch target, focus ring, and motion durations. Components
consume semantic roles; they do not introduce arbitrary values.

## States

Every interactive component family specifies:

- default, hover, focus-visible, active, disabled, error, and loading;
- committed versus uncommitted prediction state;
- correct, incorrect, and remediation state without color-only encoding;
- loading and failure behavior that preserves fallback content;
- reduced-motion equivalent.

## Density budgets

- Orientation: one dominant anchor and one primary next action.
- Reading: no more than one aside or callout competing with a paragraph.
- Instrument: no more than three primary controls initially.
- Navigation: prioritize current position, prerequisites, next step, and search.
- Mobile: stack controls and results in learning order; do not shrink desktop
  panels until labels become unreadable.

## Accessibility constraints

- WCAG 2.2 AA contrast.
- One semantic main landmark and meaningful heading order.
- Visible skip link and focus indicator.
- 44×44 CSS pixel primary touch targets.
- Controls have visible labels and programmatic names.
- All pointer actions are keyboard reachable.
- Charts have a text summary and data table.
- Motion respects `prefers-reduced-motion`.
- Status is not encoded only by color.
- Content remains usable at 200% zoom and 320–390 px widths.

## Visual QA

For a new tutorial or full visual review, inspect at 320, 375, 414, 768, 1280,
and 1440 CSS pixels. For a focused edit, choose affected narrow/wide states.
Verify:

- no unexpected horizontal overflow;
- stable line length and hierarchy;
- no overlap at large text or long translations;
- source markers remain discoverable;
- the lab reads in predict → controls → result → explanation order;
- equation and figure breakouts do not cause layout shift;
- keyboard focus is visible in every mode.

Automated screenshots help compare states but do not replace source fidelity or
accessibility review. Long headings, equations, tables, clickable labels, and
image-bearing grids must reflow without horizontal overflow or hover-only
behavior.
