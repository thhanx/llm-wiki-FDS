# LLM Wiki Operating Schema

This repository is an LLM-maintained wiki for FDS software knowledge. Treat it as a small, structured knowledge base rather than a loose document dump.

## Repository Layers

- `raw/`: Immutable source material curated by the user. Read from this directory, but do not rewrite, normalize, delete, or reorganize source files unless the user explicitly asks.
- `wiki/`: LLM-maintained Markdown pages. Create, update, cross-link, and lint these pages as the durable knowledge layer.
- `scripts/`: Local helper tools for search, linting, validation, and maintenance.

## Wiki Layout

- `wiki/index.md`: Content-oriented catalog. Update it whenever pages are added, renamed, or materially changed.
- `wiki/log.md`: Append-only chronological activity log. Add an entry after every ingest, query that creates reusable knowledge, and lint pass.
- `wiki/overview.md`: High-level synthesis of the current wiki state.
- `wiki/sources/`: One page per ingested source.
- `wiki/concepts/`: Concepts, mechanisms, APIs, workflows, and recurring ideas.
- `wiki/entities/`: Products, modules, people, organizations, repositories, files, and named systems.
- `wiki/analyses/`: Comparisons, decisions, investigations, timelines, and synthesized answers.
- `wiki/templates/`: Page templates. Do not treat templates as wiki content.
- `raw/assets/`: Local images or binary attachments referenced by raw sources.

## Naming and Linking

- Use lowercase kebab-case filenames, for example `wiki/concepts/smokeview-rendering.md`.
- Prefer stable Obsidian-style links: `[[concepts/smokeview-rendering|Smokeview rendering]]`.
- Keep page titles as a single H1 matching the human-readable title.
- Each content page should include YAML frontmatter with at least:
  - `type`: `source`, `concept`, `entity`, `analysis`, or `overview`
  - `title`
  - `status`: `stub`, `draft`, `reviewed`, or `stale`
  - `created`
  - `updated`
  - `sources` for non-source pages
- Preserve original technical names, command names, identifiers, and file paths exactly.
- Default to concise English wiki prose unless the user asks for Korean output or the source material is primarily Korean.

## Evidence Rules

- Do not invent facts. If the source does not support a claim, mark it as an open question.
- Cite evidence through source pages and raw paths. A useful pattern is `Evidence: [[sources/source-slug|Source Title]]; raw: raw/path.ext`.
- When new evidence conflicts with existing wiki content, do not silently overwrite the old claim. Add a `Conflicts` or `Revision notes` section that names both claims and their sources.
- Prefer specific dates over relative wording such as "recently", "today", or "currently".
- Keep source pages close to the source. Put broader synthesis in concept, entity, or analysis pages.

## Ingest Workflow

When the user asks to ingest a source:

1. Read `wiki/index.md`, the latest relevant entries in `wiki/log.md`, and the source file in `raw/`.
2. Identify existing pages that should be updated before creating new pages.
3. Create or update one source page under `wiki/sources/`.
4. Update relevant concept, entity, and analysis pages with cross-links and evidence.
5. Update `wiki/index.md` with one-line summaries for every created or materially changed page.
6. Append an entry to `wiki/log.md` using `## [YYYY-MM-DD] ingest | Source title`.
7. Run `python3 scripts/check_wiki.py --root .` and fix blocking issues.

## Query Workflow

When answering questions from the wiki:

1. Read `wiki/index.md` first.
2. Read relevant wiki pages and, when needed, their cited raw sources.
3. Answer from the wiki with citations to page names and raw paths.
4. If the answer produces reusable synthesis, create or update a page under `wiki/analyses/` when the user asks for the result to be preserved.
5. Log preserved query results with `## [YYYY-MM-DD] query | Question or analysis title`.

## Lint Workflow

When the user asks for a health check, or after substantial edits:

1. Run `python3 scripts/check_wiki.py --root .`.
2. Inspect for broken links, orphan pages, stale claims, duplicate pages, missing source citations, and concepts that deserve their own pages.
3. Fix mechanical issues directly.
4. For uncertain content issues, add an `Open questions` section rather than guessing.
5. Append a log entry with `## [YYYY-MM-DD] lint | Scope`.

## Maintenance Boundaries

- The LLM owns `wiki/` maintenance, but the user owns source selection and interpretation priorities.
- Keep edits scoped. Do not refactor unrelated pages while ingesting one source.
- Keep `wiki/log.md` append-only except for obvious formatting fixes to the latest entry.
- If a source is proprietary, copyrighted, or sensitive, summarize only what is needed and avoid copying long passages into the wiki.
- Git history is part of the knowledge audit trail. Avoid churn from purely cosmetic rewrites.
