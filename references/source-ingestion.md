# Source Ingestion

## Source priority

Prefer the most structured, authoritative, legally usable source:

```text
authored Markdown / LaTeX / HTML / notebooks
  > original figure, table, and diagram source
  > structured EPUB or tagged PDF
  > embedded PDF text and objects
  > PDF region crops
  > OCR
```

PDF remains useful for page geometry and final visual verification even when
authored source supplies cleaner text or equations. Record which source supplied
each block.

## Rights and safety preflight

Before content extraction:

- compute source SHA-256;
- record the source version and visibility;
- load the rights manifest and unresolved asset exceptions;
- inspect encryption, document actions, attachments, JavaScript, and malformed
  structures without executing them;
- classify sources as accepted, review-required, unsupported, or blocked.

Do not execute document macros, notebook cells, repository scripts, package
hooks, or embedded files. Do not send confidential content to external OCR,
translation, or model services without explicit approval.

## PDF preflight

Record:

- metadata, page count, page labels, and table of contents;
- text-character and text-area coverage;
- image counts and dominant image regions;
- deterministic page classification: text-rich, mixed, or image-only;
- headings and likely reading order;
- columns, headers, footers, watermarks, marginalia, footnotes, and captions;
- equations, code, tables, and layout features needing visual review;
- probable scanned pages and extraction warnings.

For a small document, inspect every page. For a large document, use a
deterministic sample including the first pages, last pages, ToC pages, and pages
from each chapter. Document thresholds and sample indices.

Preflight does not OCR. OCR is a deliberate ingestion choice after textuality
has been established.

## Stable source blocks

Each Source IR JSONL record includes:

- `source_version` and `source_id`;
- `chapter_id`, PDF page, printed label, and `section_path`;
- `block_type` and structured content;
- normalized bounding box `[x0, y0, x1, y1]`;
- extraction method and confidence;
- content checksum;
- license scope;
- review status and notes.

Use deterministic IDs derived from source version, chapter, PDF page, block
type, and local sequence. Do not hash cleaned prose into the identifier: a small
correction should change the checksum without breaking every link. Do not use
random UUIDs.

## Reading order and cleanup

- Preserve the PDF's page coordinate system in metadata.
- Detect columns and regions before sorting blocks.
- Attach captions to figures and tables.
- Keep code indentation and language.
- Preserve symbols, units, subscripts, superscripts, and equation numbering.
- Remove repeated headers and footers only with an explicit, reviewable rule.
- Store raw extraction evidence separately from normalized text.
- Never fill missing source text by generation.

When original authored content disagrees with the PDF, create a conflict record.
Do not silently choose the version that is easier to parse.

## OCR

Use OCR only for image-only or unusable text regions. Record:

- OCR engine and version;
- language packs;
- image preprocessing;
- region and page;
- confidence;
- manual review status.

Equations, tables, mixed-script text, vertical text, and uncommon diacritics are
high-risk even when OCR confidence appears high. Verify against rendered pages.

## Corrections

Source IR is immutable extraction evidence. Apply corrections as explicit patch
records containing:

- target source ID and original checksum;
- corrected field;
- old and new values;
- reason and evidence;
- reviewer and timestamp;
- resulting checksum.

The compiled current view may merge patches, but audits must retain the original
record and patch history.

## Debug artifacts

Produce:

- extracted block JSON;
- page PNGs;
- page overlays with block IDs and bounding boxes;
- extraction coverage by page and block type;
- low-confidence and unsupported-block reports;
- asset inventory with checksums and license scope.

Debug artifacts are evidence, not automatically publishable assets.

## Ingestion release checks

- Page count and page labels are reconciled.
- Headings and reading order match representative rendered pages.
- Every equation, figure, table, and code block in released scope has provenance.
- Captions point to the correct asset.
- Unsupported or low-confidence blocks remain visible to reviewers.
- Stable IDs remain unchanged when unrelated source content changes.
