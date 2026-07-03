---
name: llm-wiki-lint
description: Health-check and repair this repository's local FDS LLM wiki. Use when the user asks to lint, audit, validate, clean up, or inspect wiki health; find broken links, orphan pages, missing frontmatter, stale claims, contradictions, duplicate concepts, missing source citations, or index/log drift; or run maintenance after substantial wiki edits.
---

# LLM Wiki Lint

## Overview

Use this skill only in the local `llm-wiki-FDS` repository. It combines mechanical validation with a content-health pass over the maintained wiki.

## Required Context

Before making fixes, read:

- `AGENTS.md`
- `wiki/index.md`
- `wiki/log.md`
- the pages reported by the validator or implicated by the user's lint scope

## Mechanical Check

Run:

```bash
python3 scripts/check_wiki.py --root .
```

Use `--strict-orphans` when the user wants orphan pages treated as blocking errors.

Fix blocking issues directly when the correction is clear:

- broken `[[links]]`
- missing required frontmatter keys
- incorrect page type
- index entries missing for existing pages
- log format drift

## Content-Health Check

Inspect for issues the script cannot fully decide:

- claims that lack source links
- claims likely superseded by newer source pages
- contradictions between source-backed pages
- duplicate or overlapping concept/entity pages
- important concepts mentioned repeatedly but lacking pages
- pages with no inbound links
- source pages that were ingested but not reflected in synthesis pages
- stale `updated` dates after substantive edits

For uncertain content issues, add `Open Questions`, `Conflicts`, or `Revision notes` sections rather than inventing a resolution.

## Completion

After fixes:

1. Run `python3 scripts/check_wiki.py --root .` again.
2. Append `## [YYYY-MM-DD] lint | Scope` to `wiki/log.md` unless the user asked for a read-only audit.
3. Report errors fixed, warnings remaining, and content issues requiring user judgment.
