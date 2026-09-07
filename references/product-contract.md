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

For focused edits, retain the existing representation and update the affected
content, bindings, behavior, and checks. Study and audit requests produce
diagnoses unless implementation is also requested.

A new tutorial project contains:

- rights and book manifests;
- Source, Learning, and Design IR, plus Interaction IR for warranted labs;
- source-bound chapter content;
- interaction model code, deterministic tests, and static fallbacks for each lab;
- local licensed assets;
- a production build;
- audit reports and known limitations.

The skill bundle itself provides schemas, templates, examples, references, and
validators. It does not claim that the companion compiler exists in every target
repository.

## Chapter outcome contract

A substantive chapter needs a thesis, prerequisites, three to seven measurable
objectives, source-faithful explanation, a checked worked example, misconception
handling, retrieval, transfer, summary/glossary support, and source/license
notes. A core lab appears only when the Interaction Value Score warrants it.

These are outcomes, not a fixed visual order. Select a macrostructure from
`learning-structures.md` and compose the elements around the learner's cognitive
job. A proof studio, field guide, and case dossier should not share one rigid
chapter template. Short appendices and reference entries may use an explicitly
documented reduced contract.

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

For a new tutorial or release, use `verification.md` and `quality-gates.md`:

- released content passes rights and provenance gates;
- equations, units, figures, and test oracles are manually checked;
- production build, internal links, representative browsers, keyboard behavior,
  no-JavaScript, and promised offline behavior are exercised;
- known partial coverage is visible in the product and the delivery report;
- exact commands and artifact paths are reproducible.

Completion is relative to the request. A verified one-chapter tutorial can
complete a one-chapter assignment. A representative chapter does not complete
a request for the whole book, and a local build does not establish publication.
