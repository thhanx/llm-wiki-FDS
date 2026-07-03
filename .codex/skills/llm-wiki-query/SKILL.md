---
name: llm-wiki-query
description: Answer questions from this repository's local FDS LLM wiki. Use when the user asks about accumulated wiki knowledge, wants a source-backed answer, comparison, explanation, timeline, or synthesis from wiki/ and raw/ content, or asks to preserve a useful answer as a reusable analysis page.
---

# LLM Wiki Query

## Overview

Use this skill only in the local `llm-wiki-FDS` repository. It answers from the maintained wiki first, then raw sources when needed.

## Required Context

Before answering, read:

- `AGENTS.md`
- `wiki/index.md`
- relevant pages listed in the index
- relevant raw sources only when wiki pages are insufficient or claims need verification

Use local search commands when useful. Prefer `rg` if available; otherwise use `find`, `grep`, or direct file reads.

## Workflow

1. Clarify the question only if the requested scope is ambiguous enough to change the answer.
2. Read `wiki/index.md` and select likely source, concept, entity, and analysis pages.
3. Read selected pages fully enough to identify evidence, conflicts, and gaps.
4. Verify against raw sources when the answer depends on exact wording, numbers, dates, code, or high-stakes technical detail.
5. Answer with citations to wiki pages and raw paths.
6. Distinguish supported facts, synthesis, and open questions.
7. If the user asks to save the result, create or update a page in `wiki/analyses/`, update `wiki/index.md`, append `## [YYYY-MM-DD] query | Title` to `wiki/log.md`, then run `python3 scripts/check_wiki.py --root .`.

## Answer Style

- Keep answers concise unless the user asks for depth.
- Cite the specific wiki pages used and include raw paths when relevant.
- Do not treat the base model's memory as evidence for FDS claims.
- If the wiki lacks enough information, say what is missing and suggest the next source to ingest.
- Use Korean when the user asks in Korean unless the preserved wiki page should follow an English convention.

## Preservation Rules

Preserve an answer only when the user asks or when the result is clearly reusable and the user agrees. Use `wiki/templates/analysis.md` as the shape, and keep evidence links explicit.
