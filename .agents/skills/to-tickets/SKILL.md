---
name: to-tickets
description: Breaks a local feature into independently verifiable slices in TICKETS.md. Use when the user says "/to-tickets", "split this spec into tickets" or "plan incremental delivery". Do not use for drafting SPEC.md (to-spec) or implementing the work.
metadata:
  version: 1.0.0
  status: active
  last-reviewed: 2026-12-20
  risk: low
  owner: ContextEngineering maintainers
  source-repository: https://github.com/Tariatan/ContextEngineering
  adapted-from: https://github.com/mattpocock/skills (skills/engineering/to-tickets, MIT, Copyright (c) 2026 Matt Pocock)
---

# To Tickets

## Critical

- Keep all tickets local. Preserve completed checks, existing IDs, evidence and user edits. Never infer completion from a plan.

## Scope

- Use for: work that benefits from incremental delivery or investigation.
- Not for: automatically decomposing every experiment.
- Prerequisites: an identifiable experiment, plan or conversation with observable outcomes.

## Instructions

1. **Read**: Find the matching `docs/experiment/<idea>/` and read SPEC.md and TICKETS.md if present. For a new idea use a descriptive lowercase kebab-case folder. Expected: one destination and a list of intended outcomes.
2. **Slice**: Start with the smallest useful end-to-end behavior. Give each subsequent ticket an independently observable result. Isolate unresolved feasibility questions as investigation tickets with a concrete observation to collect. Expected: a sequence of demonstrations across the necessary layers.
3. **Write**: Use one `TICKETS.md` in that folder. Give each ticket a heading such as `## T01. Warn on a matching identifier`, optional `Depends on T01` and unchecked Markdown acceptance items. Continue after the highest ID. Expected: one stable heading per outcome, with only genuine blockers listed.
4. **Reconcile**: Trace each acceptance criterion to a ticket. Resolve missing or circular dependencies and duplicates. Flag obsolete or conflicting work for review before removing it. Expected: report the path, first unblocked ticket and any coverage gaps.

## Examples

- "Split the duplicate detection spec into tickets." Start with a visible warning for an exact match, then cover ambiguous matches.
- "Add offline support to the ticket plan." Append the new behavior and preserve earlier progress.

## Troubleshooting

If only one useful slice exists, keep one ticket. Avoid separate database, UI and testing tickets for that behavior.
