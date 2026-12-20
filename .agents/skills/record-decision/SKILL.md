---
name: record-decision
description: Records confirmed trade-offs in docs/DECISIONS.md. Use when the user says "record this decision", "promote this experiment", "supersede D003" or settles a consequential design choice. Do not use for provisional ideas (to-spec) or definitions (domain-modeling).
metadata:
  version: 1.0.0
  status: active
  last-reviewed: 2026-12-20
  risk: low
  owner: ContextEngineering maintainers
  source-repository: https://github.com/Tariatan/ContextEngineering
---

# Record Decision

## Critical

- Obtain confirmation before recording a choice unless the user already requested that record. Never treat passing tests, completed tickets or silence as acceptance.
- Remove only the accepted experiment after verifying the record. Preserve unrelated files, unrecorded evidence and unresolved work.

## Scope

- Use for: durable design choices, reversals and accepted experiments.
- Not for: session history, routine implementation notes or rejected experiments.
- Prerequisites: a specific choice and a supported reason.

## Instructions

1. **Qualify**: Offer a record only when reversal is costly, the rationale is difficult to infer and the choice involved a real trade-off. Honor explicit recording requests. Expected: one candidate with a known constraint and consequence, or no change.
2. **Confirm**: Read related entries in `docs/DECISIONS.md`. For promotion, read the named `docs/experiment/<idea>/` contents and compare findings with the acceptance criteria. Ask about missing rationale, conflicting evidence or unclear acceptance. Expected: an explicitly accepted outcome and permission to record it.
3. **Record**: Create `docs/DECISIONS.md` with heading `# Design Decisions` only when needed. Reuse an equivalent entry. Otherwise append the next ID after the highest existing number, starting with `## D001. Short descriptive title`. Explain the choice, constraint and trade-off in one or two short paragraphs that stand alone. Expected: one unique entry with no dependency on temporary files.
4. **Supersede**: For a reversal, preserve the earlier reasoning and add a line such as `Superseded by D004.` to the old entry. Expected: the replacement exists and the current choice is clear.
5. **Retire**: For an approved promotion, reread the saved entry and verify it preserves the accepted result. Inspect the exact experiment folder and references to it. If work remains, evidence would be lost, links would break or the path is ambiguous or redirected, retain the folder and report why. Otherwise remove only the reviewed SPEC.md and TICKETS.md if present, then remove that folder only if empty. Expected: report the decision ID and what was removed or retained.

## Examples

- "Record why imports cannot replace newer data." Capture the data-loss risk and the consequence for older imports.
- "Promote the offline trial." Verify its result and retire only that completed trial.

## Troubleshooting

If an experiment covers several choices, preserve it until all outcomes and outstanding work are accounted for. A repeated request must not create another copy of the same decision.
