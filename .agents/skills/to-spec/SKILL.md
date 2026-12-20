---
name: to-spec
description: Turns a discussion into a local experimental SPEC.md. Use when the user says "/to-spec", "write an experiment spec" or "capture this idea for investigation". Do not use for a design interview (grill-with-docs), implementation tickets (to-tickets) or confirmed choices (record-decision).
metadata:
  version: 1.0.0
  status: active
  last-reviewed: 2026-12-20
  risk: low
  owner: ContextEngineering maintainers
  source-repository: https://github.com/Tariatan/ContextEngineering
  adapted-from: https://github.com/mattpocock/skills (skills/engineering/to-spec, MIT, Copyright (c) 2026 Matt Pocock)
---

# To Spec

## Critical

- Keep the proposal provisional. Do not publish, implement, create tickets or change decisions.

## Scope

- Use for: capturing or revising one idea under investigation.
- Not for: recording accepted architecture or maintaining a complete product description.
- Prerequisites: a proposal in the conversation or a named local source.

## Instructions

1. **Identify**: Read the proposal, relevant code, existing decisions and any glossary. Separate known behavior from hypotheses. Expected: one question the experiment should answer.
2. **Locate**: Reuse the matching `docs/experiment/<idea>/SPEC.md` or choose a descriptive lowercase kebab-case folder under `docs/experiment/`. Ask if several match. Expected: one local destination per idea.
3. **Synthesize**: Write the problem, proposed behavior, observable acceptance criteria and what result would rule the idea out. Include constraints, exclusions and open questions only when useful. Preserve existing evidence and separate conflicting requirements. Expected: a short SPEC.md that makes uncertainty explicit.
4. **Review**: Compare the draft with the discussion and any adjacent TICKETS.md. Flag mismatches without changing tickets. Expected: report the path and unresolved questions. Leave the experiment open until the user accepts or abandons it.

## Examples

- "Capture this duplicate warning idea for investigation." Specify when a warning appears and when it would be a false positive.
- "Revise the spec after the offline trial." Preserve observed results and update the hypothesis.

## Troubleshooting

If success is undefined, mark it as an open question. Never invent a threshold.
