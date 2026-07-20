# Product Contract

## Definition

Tutorial Creator produces a browser-native learning system from legally usable
source material. The system is:

- source-grounded and page-level auditable;
- structured around measurable learning objectives;
- interactive only where manipulation reveals a mechanism;
- statically readable without JavaScript;
- accessible, offline-capable, and deterministic where practical;
- maintainable when the source changes.

The product is not a PDF iframe, generic summary, chatbot wrapper, marketing
landing page, slide deck, or gallery of unrelated widgets.

## Inputs

Supported source classes include:

- PDF, tagged PDF, or scanned PDF;
- Markdown, MDX, LaTeX, HTML, EPUB, and notebooks used as data;
- source repositories containing authored text and original figures;
- several related documents with an explicit source-priority policy.

Treat every input as untrusted. Rights and security checks happen before
transformation. A source type may be accepted for inventory while its extractor
remains unsupported; record that limitation instead of using an implicit
fallback.

## Required project decisions

Record:

- title, author, source version, checksum, and source language;
- target audience, prerequisites, UI locale, and accessibility needs;
- chapter scope and fidelity/translation/tutorialization intent;
- public, private, or local-only output;
- redistribution, derivative-work, translation, commercial, and asset rights;
- existing framework, offline requirement, and deployment boundary;
- which decisions are assumptions and who must review them.

Routine preferences may use documented defaults. Rights, publication scope, and
use of confidential content by external services are not routine defaults.

## Outputs

A complete tutorial project contains:

- rights and book manifests;
- Source, Learning, Interaction, and Design IR;
- source-bound chapter content;
- interaction model code and deterministic tests;
- static fallbacks;
- local licensed assets;
- a production build;
- audit reports and known limitations.

The skill bundle itself provides schemas, templates, examples, references, and
validators. It does not claim that the companion compiler exists in every target
repository.

## Default chapter contract

A substantive chapter should contain:

1. thesis and why the chapter matters;
2. prerequisites;
3. three to seven measurable objectives;
4. concept map or dependency overview;
5. source-faithful reading;
6. worked example;
7. one core lab only when the Interaction Value Score warrants it;
8. three retrieval checks;
9. one misconception or failure mode;
10. one transfer task;
11. summary and glossary;
12. source and license notes.

Short appendices and reference chapters may use an explicitly documented
reduced contract.

## Default behavioral contract

- Core prose, equations, figures, captions, questions, summary, glossary, and
  sources render without JavaScript.
- Interactive formula, numbers, charts, and explanation use one domain model.
- Learning state stays in the browser by default and can be cleared.
- No analytics, accounts, external tutor, or remote asset is added without need
  and authorization.
- A failed widget does not hide the chapter.
- UI instructions are clearly separated from factual source claims.
- External updates are dated and independently cited.

## Definition of done

Use `references/verification.md` and `references/quality-gates.md`. At minimum:

- released content passes rights and provenance gates;
- equations, units, figures, and test oracles are manually checked;
- production build, internal links, representative browsers, keyboard behavior,
  no-JavaScript, and promised offline behavior are exercised;
- known partial coverage is visible in the product and the delivery report;
- exact commands and artifact paths are reproducible.

Do not use "complete" for a representative chapter prototype.
