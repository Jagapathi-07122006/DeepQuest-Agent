# Explainability

## Decision / Reasoning
DeepQuest Agent accepts a non-empty research question and a list of source records. Each source record contains a unique `id` and a `notes` string. It creates investigation prompts using deterministic sentence splitting and question-term overlap. These prompts are organizational suggestions, not conclusions.

The evidence organizer splits each source note into sentences and retains sentences containing at least one meaningful term from the research question. It records the source ID and exact sentence text. This is a candidate evidence retrieval heuristic: lexical overlap does not establish entailment, relevance, or factual reliability.

The brief combines the original question, generated subquestions, candidate evidence, and explicit evidence gaps. If no sentence matches, it reports that the supplied notes did not yield a lexical match rather than inventing an answer.

## Inputs / Data sources
The only data sources are caller-supplied JSON fields:
- `question`: non-empty research question.
- `sources`: list of objects with unique non-empty `id` and non-empty `notes`.

No external search engine, publication database, browser, LLM, or citation service is used.

## Implementation
- `src/deepquest/core.py` validates records, tokenizes the question, creates subquestions, extracts candidate sentences, and assembles the brief.
- `src/deepquest/cli.py` loads a JSON request and prints a JSON report.
- `tests/test_core.py` covers validation, subquestion generation, traceable evidence extraction, and no-match behavior.
- `tools/*.yaml` describe question decomposition, evidence organization, and brief generation.
- `skills/traceable-research-workflow/SKILL.md` documents the intended workflow.

## Limits / Known issues
DeepQuest Agent is a deterministic local prototype. It does not browse the web, read PDFs, verify source authenticity, resolve contradictions, perform semantic entailment, or establish factual truth. Sentence splitting and keyword matching are intentionally simple and may miss relevant evidence or retrieve irrelevant text. Human review is required before treating candidate sentences as support for a research claim.
