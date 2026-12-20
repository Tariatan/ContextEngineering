---
name: grill-with-docs
description: Interviews the user about a design and captures agreed terms and decisions. Use when the user says "/grill-with-docs" or "challenge this design and document the decisions". Do not use for discussion without documentation (grill-me) or drafting SPEC.md (to-spec).
metadata:
  version: 1.0.0
  status: active
  last-reviewed: 2026-12-20
  risk: low
  owner: ContextEngineering maintainers
  source-repository: https://github.com/Tariatan/ContextEngineering
  adapted-from: https://github.com/mattpocock/skills (skills/engineering/grill-with-docs, MIT, Copyright (c) 2026 Matt Pocock)
---

# Grill with Docs

## Critical

- Keep proposals provisional. Permission to discuss a design does not authorize implementation or experiment removal.

## Scope

- Use for: design interviews where terminology or reasoning should survive the conversation.
- Not for: a single clarification or summarizing a settled plan.
- Prerequisites: load the `grilling`, `domain-modeling` and `record-decision` skills by name as needed.

## Instructions

1. **Orient**: Read relevant code, existing decisions in `docs/DECISIONS.md`, any glossary and the named experiment. Expected: known constraints separated from questions for the user.
2. **Interview**: Use `grilling` for the interview. Apply `domain-modeling` when a term affects the answer. Ask about alternatives and what would disprove the preferred option. Expected: confirmed understanding of the choices and remaining uncertainties.
3. **Capture**: Use `domain-modeling` for agreed vocabulary and `record-decision` for consequential choices, following their confirmation rules. Expected: a short list of changes and open questions, with no automatic spec or tickets.

## Examples

- "Grill me and document how restore should work." Explore stale data and failure cases.
- "Challenge our storage choice and capture the reasoning." Compare deployment constraints before offering a decision.

## Troubleshooting

If evidence is missing, state what an experiment could settle. Leave the choice open.
