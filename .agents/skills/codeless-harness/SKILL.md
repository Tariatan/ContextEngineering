---
name: codeless-harness
description: "Plans AGENTS.md, evidence ownership, dated decisions, trials and CalVer for personal or knowledge projects. Use when harness-generator selects codeless, or for 'organize my research workspace' or 'refresh my Markdown project harness'. Do not use for shipped software (software-harness) or routine journal entries."
metadata:
  version: 2.0.0
  status: active
  owner: ContextEngineering maintainers
  last-reviewed: 2026-12-25
  source-repository: https://github.com/Tariatan/ContextEngineering
  risk: low
---

# Codeless harness

## Critical

Return drafts only. Follow the approval and verification steps in `harness-generator`.

## Scope

- Use for: maintained knowledge, personal plans, creative projects, research and reusable content libraries.
- Not for: a software product with extensive documentation.
- Prerequisites: the target inventory and scope from `harness-generator`.

## Instructions

1. **Map**: Start from the questions the owner returns to. Identify existing profiles, preferences, plans, observations, outcomes, reports and agents that consume them. Distinguish owner statements, observations, interpretations and proposals. Expected: one authoritative location per kind of information, plus unresolved conflicts.
2. **Reconcile**: For a migration, compare each legacy memory section against those sources. Preserve dates, source, uncertainty, approved wording, rejected claims and contrary evidence. Compare effective dates rather than file timestamps. Keep unique history in the relevant record or a dated assessment. Expected: a disposition for each section and a list of affected readers. Retain the original while information is unresolved or a reader still depends on it.
3. **Orient**: Organize README around common questions and link to existing answers. In AGENTS.md route each update to its record and specify editing authority and verification. Point dependent agents directly to the governing field for mutable thresholds and criteria. Preserve privacy limits and user-owned plans. Skip irrelevant build or test sections. Expected: short navigation and operational rules without a second profile or running diary.
4. **Decide**: Use a domain heading such as `# Career Decisions`. Include only confirmed choices with meaningful costs in time, money or missed alternatives and reasoning hard to recover from current records. Describe the trade-off, known effective date or earliest documented period and a condition for reconsideration when useful. Link to mutable values. Expected: stable IDs, with facts, preferences and proposed commitments kept out of the log.
5. **Revisit**: Check whether circumstances still apply. On owner confirmation, date a retirement and explain why even without a successor. Link replacements when present. Expected: earlier reasoning retained and current choices distinguishable.
6. **Explore**: For an actual open question, propose a local experiment with a hypothesis, practical action, observable evidence and conditions to continue, revise or stop. Reuse an existing plan for timing. Never invent success thresholds, commitments or outcomes. Expected: a focused inquiry only when justified.
7. **Close**: Route a confirmed finding to the appropriate fact, preference, plan, assessment or decision. Preserve useful negative results. Allow an inconclusive trial to end without a decision. Expected: the owner can retrieve the evidence after retirement.
8. **Version**: Use the existing version policy when present. Otherwise give the CalVer procedure below one home in the target and reference it from other readers. Expected: one root changelog and no revision for an unchanged refresh.

## CalVer

- The newest heading in `CHANGELOG.md` defines the repository version. Use `## [YYYY.MM.DD.N]` with the local completion date. Reread before writing. Start at 1 each day or increment that date's highest counter. Preserve individual component versions.
- Group a meaningful change to strategy, workflow or maintained deliverables into one revision. Skip routine observations, tracker updates, generated reports, unfinished work and cosmetic edits. Use Keep a Changelog categories, newest first, with no Unreleased section.
- For a new log, start with `# Changelog` and the actual approved change. Preserve prior history. For an existing CalVer log and after applying changes, run `python -I scripts/check-calver.py <absolute-changelog-path>` from this skill directory when Python 3 is available. Report errors or an unavailable check. Preserve numbering. Keep sensitive details in their original records.

## Examples

- A coaching workspace keeps the current routine, measurements and trial rationale separate. A measurement belongs in the existing progress record.
- A design workspace distinguishes fixed dimensions from preferences and proposed layouts. An abandoned layout can leave a useful finding without becoming a policy.

## Troubleshooting

When a dated report conflicts with a tracker, keep both sources visible and ask about the disputed fact. Do not infer consent from a plan or completion from an elapsed date.
