---
name: llm-wiki-ingest
description: Ingest curated source material into this repository's local LLM-maintained FDS wiki. Use when the user asks to process, import, summarize, file, integrate, or add a document from raw/ into wiki/; update source, concept, entity, analysis, index, and log pages; or turn new source material into durable cross-linked Markdown knowledge.
---

# LLM Wiki Ingest

## Overview

Use this skill only in the local `llm-wiki-FDS` repository. It turns immutable source material under `raw/` into maintained Markdown knowledge under `wiki/`.

## Required Context

Before editing, read:

- `AGENTS.md`
- `wiki/index.md`
- the latest relevant entries in `wiki/log.md`
- the source file or files under `raw/`

If the user provides a URL instead of a local source, fetch it only when browsing/network access is available and allowed. Otherwise ask the user to place the source under `raw/`.

## Workflow

1. Identify the source title, origin, date, author, raw path, and source type.
2. Search existing wiki pages for related source, concept, entity, and analysis pages.
3. Create or update one page in `wiki/sources/` using `wiki/templates/source.md` as the shape.
4. Update relevant pages in `wiki/concepts/`, `wiki/entities/`, or `wiki/analyses/` with source-backed claims and `[[links]]`.
5. Preserve uncertainty. Add `Open Questions`, `Conflicts`, or `Revision notes` instead of guessing.
6. Update `wiki/index.md` for every created or materially changed page.
7. Append to `wiki/log.md` using `## [YYYY-MM-DD] ingest | Source title`.
8. Run `python3 scripts/check_wiki.py --root .` and fix blocking issues before finishing.

## Page Rules

- Use lowercase kebab-case filenames.
- Add YAML frontmatter with `type`, `title`, `status`, `created`, `updated`, and either `raw_path` for sources or `sources` for synthesized pages.
- Cite the raw source path on source pages and cite source pages from synthesized pages.
- Keep copied text short. Prefer concise paraphrase and structured extraction.
- Do not edit files under `raw/` unless the user explicitly asks.
- Do not create broad synthesis pages when a narrow source page is enough.

## Completion

Report the source ingested, pages created or updated, validation result, and any open questions that need user judgment.
