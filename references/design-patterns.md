# Design Patterns for Interactive Tutorial Books

Use this reference when planning the information architecture, chapter template, navigation, visual system, or delivery architecture.

## 1. Combine a book, laboratory, and assessment system

A strong tutorial site combines these learning roles as the content warrants:

1. **Book layer**: a coherent, source-grounded narrative that remains useful as ordinary reading.
2. **Laboratory layer**: concept-specific calculators, simulations, diagrams, traces, or data explorers when interaction adds learning value. Otherwise use a checked static example.
3. **Assessment layer**: immediate self-checks, explanations, and targeted remediation.
4. **Tutor layer**: an optional grounded conversational interface. It must not be the only way to learn or navigate.

Do not replace the book layer with disconnected cards. Do not replace the laboratory layer with a generic chat box.

## 2. Use an ecosystem model without coupling the core site to every resource

A book may have companion code, lecture slides, videos, datasets, exercises, and community links. Expose these resources at the point where they support a learning goal.

Recommended placements:

- Companion code next to the corresponding algorithm or implementation note.
- Slides and videos in a chapter resource panel.
- Datasets next to the interaction that uses them.
- Community links on the home page or course page, not inside every paragraph.
- Search across chapter titles, headings, glossary terms, and code symbols.

The core reading path must still work when companion services are unavailable.

## 3. Prefer a chapter-oriented site for long sources

Use a multi-page structure for books with several chapters. A typical route map is:

```text
/
/chapters/<chapter-id>/
/glossary/
/search/
/resources/
/about-source/
```

The home page should answer four questions quickly:

- What will the learner understand?
- Who is the tutorial for?
- What should the learner know first?
- Where should the learner begin?

Chapter cards should show the objective, approximate effort, prerequisites, and interaction type. They should not use vague labels such as "Explore" without context.

## 4. Keep a stable contract, vary the learning structure

Every substantive chapter must satisfy the product's outcome contract:
motivation, measurable objectives, prerequisites, source-grounded explanation,
checked example, misconception handling, retrieval, transfer, navigation, and
source notes. These elements do not require one universal order.

Choose a macrostructure from `learning-structures.md` before composing the page.
A Concept Ladder commonly moves from intuition to formal model and lab; a
Workflow Debugger starts from an outcome and observable trace; a Field Guide is
index-first; a Case Dossier may withhold consequences until after learner
judgment.

Place an interaction where the learner has enough context to predict but has not
yet seen every consequence. Do not park every lab at the end of a long chapter.

## 5. Apply progressive disclosure

Show one primary question and at most three primary controls on first view. Put advanced parameters behind an expandable section or preset selector.

A good disclosure sequence is:

```text
question -> prediction -> minimal controls -> observable result
         -> explanation -> advanced controls -> transfer question
```

Use defaults that produce an informative state. Avoid empty plots, degenerate configurations, or error states as defaults.

## 6. Keep prose and widgets loosely coupled

Store chapter prose in Markdown or MDX. Give each widget a stable identifier and a narrow mounting contract. Load only the widgets used by the current chapter.

A useful widget module boundary is:

```ts
export interface TutorialWidget {
  id: string;
  mount(root: HTMLElement, initialState?: unknown): Cleanup | void;
  serialize?(state: unknown): string;
  deserialize?(value: string): unknown;
}
```

The exact framework may differ. The separation is the important part.

The page must render the chapter text even when the widget fails. Show a static fallback, worked example, or formula next to any essential interaction.

## 7. Use one model for all linked views

A calculator, formula, plot, diagram, and explanation often describe the same system. Implement one domain model and derive every view from it.

Bad pattern:

- The formula uses one constant.
- The plotted curve uses another constant.
- The prose describes a third convention.

Good pattern:

```text
validated domain model
├── numerical outputs
├── formula substitutions
├── diagram state
├── plot series
└── explanation rules
```

Keep deterministic test vectors next to the domain model.

## 8. Make navigation support learning, not only browsing

Provide:

- Persistent chapter navigation.
- In-page table of contents for long chapters.
- Scroll-position highlighting.
- Stable heading anchors.
- Previous and next links.
- Search with contextual snippets.
- Prerequisite and remediation links.
- Optional local progress tracking.

Do not require an account for local progress. Do not add analytics without explicit user request.

## 9. Use an academic visual system

Favor a readable long-form publication over an application dashboard.

Recommended defaults:

- Main prose line length around 65 to 80 characters.
- A clear heading hierarchy with generous vertical spacing.
- Restrained accent colors.
- Monospace text for symbols, code, and numeric readouts.
- Captions adjacent to figures.
- Visible keyboard focus.
- Color-independent legends and states.
- Reduced-motion behavior for animation.
- Responsive layouts at narrow mobile widths.

Use cards and panels only where they communicate grouping. Avoid wrapping every paragraph in a card.

## 10. Prefer static-first delivery

For a self-contained learning site, prefer:

- Pre-rendered chapter pages.
- A compile-time search index.
- Per-chapter JavaScript or interactive islands.
- Local figures, fonts already available to the project, and libraries.
- URL or local storage for shareable or persistent state.
- No mandatory backend for reading, search, quizzes, or deterministic widgets.

Add a server only for capabilities that truly require it, such as managed user accounts, collaborative annotations, or an LLM tutor.

Performance rules:

- Do not ship every chapter's widget code on every page.
- Lazy-load large datasets and runtimes.
- Reserve layout space for figures and widgets to reduce visual shifting.
- Compress raster assets and preserve vector graphics where appropriate.
- Avoid a single monolithic page for a long book.

## 11. Preserve provenance visibly

Every chapter and interaction should expose where its content came from. Use compact page references in the main flow and a detailed source panel when needed.

Distinguish:

- Direct source content.
- Derived equations or values.
- New teaching examples.
- External updates.

Never present a generated example as a quotation or as an example from the book.

## 12. Common anti-patterns

Reject or redesign these patterns:

- A PDF iframe plus a generic chatbot.
- Decorative animation without a prediction or explanatory payoff.
- One generic chart template applied to every chapter.
- A control panel with many unexplained parameters.
- A quiz that gives only right or wrong feedback.
- A tutor that answers without page citations.
- A site that requires JavaScript to expose the source text.
- Silent modernization of an older source.
- Duplicated formulas in prose and widget code with no shared tests.
- A polished landing page hiding incomplete chapter coverage.
