---
name: domain-modeling
description: Clarifies domain concepts and maintains an optional GLOSSARY.md. Use when the user asks "what do we call this", "distinguish these terms" or "update the glossary". Do not use for technical choices (record-decision) or module boundaries (codebase-design).
metadata:
  version: 2.0.0
  status: active
  last-reviewed: 2026-12-20
  risk: low
  owner: ContextEngineering maintainers
  source-repository: https://github.com/Tariatan/ContextEngineering
  adapted-from: https://github.com/mattpocock/skills (skills/engineering/domain-modeling, MIT, Copyright (c) 2026 Matt Pocock)
---

# Domain Modeling

## Critical

- Create a glossary only when the user or project instructions explicitly request one. Keep tentative vocabulary in the conversation or the relevant experiment.

## Scope

- Use for: definitions, ambiguous terms and domain boundaries.
- Not for: recording architecture decisions or reading established vocabulary.
- Prerequisites: none.

## Instructions

1. **Locate**: Follow an existing GLOSSARY-MAP.md to the relevant context. Otherwise use the project's existing glossary. Ask if the context is unclear. Expected: a glossary path or discussion only.
2. **Challenge**: Compare the proposed meaning with existing terms, code and tests. Try an edge case where two similar terms give different answers. Surface conflicts and ask which meaning should apply. Expected: an agreed distinction or an open question.
3. **Capture**: For an enabled glossary, read `references/glossary-format.md` before editing. Update only confirmed terms in the appropriate context. Otherwise state the agreed vocabulary in the discussion. Expected: one definition per concept, free of implementation details.

## Examples

- "Are a snapshot and a backup interchangeable?" Ask whether a snapshot imported from another device counts as a backup.
- "Update the glossary with the agreed definition of transfer." Add it to the existing financial context.

## Troubleshooting

If two contexts use the same word differently, qualify each meaning and preserve both.
