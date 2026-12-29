# Context Engineering

Reusable, project-agnostic agents and skills, meant to be shared across repositories.

This repository is standalone: its agents and skills reference only each other and the files under `docs/`, and never anything outside the repository.

## Agents

- **[Reviewer](.agents/reviewer/reviewer.agent.md)** — senior-engineer code review for pull requests, local diffs, or uncommitted changes. Language-agnostic, with dedicated skills for C# and Rust.
- **[Class Optimizer](.agents/class-optimizer/class-optimizer.agent.md)** — optimizes a single class for Single Responsibility adherence, efficiency, and dead/redundant code, and applies the fixes directly (unlike Reviewer, which only reports).
- **[Harness Generator](.agents/harness-generator/harness-generator.agent.md)** - assesses the repository, selects `software-harness` or `codeless-harness` and checks proposed changes against DRY and PROSE before approval and verification. Install both skills with the agent for automatic selection.

## Skills

Skills refine an agent's behavior for a specific language or concern. They are referenced by agents.

- `.agents/skills/software-harness/SKILL.md` - project boundaries, release conventions, verification and architectural trade-offs for software.
- `.agents/skills/codeless-harness/SKILL.md` - record ownership, strategy decisions, trials and calendar versions for personal and knowledge workspaces.
- `.agents/skills/check-logging/SKILL.md` — language-agnostic structured-logging review checklist.
- `.agents/skills/check-changelog-versioning/SKILL.md` — deterministic changelog (Keep a Changelog) and SemVer version-bump check.
- `.agents/skills/check-srp/SKILL.md` — Single Responsibility, efficiency, and dead-code checklist for a class; referenced by both Reviewer (report) and Class Optimizer (fix).
- `.agents/skills/edit-memory-file/SKILL.md` — procedure for creating or editing `MEMORY.md` and its topic files (index format, load limits, what to save or prune); standalone, not referenced by an agent.
- `.agents/skills/agent-skill-review/SKILL.md` - reviews a skill folder against the SKILL.md template (frontmatter, body and scope rules in its `references/`) and reports blockers, warnings and advisories with a PASS or FAIL verdict; standalone, not referenced by an agent.
- `.agents/skills/custom-agent-review/SKILL.md` - reviews a custom agent (`*.agent.md` and its folder) against the custom agent authoring guide with 36 checks (frontmatter and body rules in its `references/`) and reports blockers, warnings and advisories with a PASS or FAIL verdict; standalone, not referenced by an agent.
- `.agents/skills/check-code-quality/SKILL.md` - correctness, security, architecture, dependency and design-complexity checklist; referenced by Reviewer, and usable by an implementing agent while it writes code.
- `.agents/skills/skill-creator/SKILL.md` - authors, extracts or updates a `SKILL.md` per the skill authoring guide and template; standalone, not referenced by an agent.
- `.agents/skills/writing-for-agents/SKILL.md` - reference for writing any document an agent consumes (skills, `AGENTS.md` / `CLAUDE.md`, pointed-at docs): context pointers, information hierarchy, completion criteria, leading words, with skill mechanics and pruning in its `references/`; adapted from an MIT-licensed upstream (credit in its `metadata`); standalone, not referenced by an agent.
- `.agents/skills/grilling/SKILL.md` - relentless interview in rounds of numbered questions with recommended answers, until every branch of a plan's design tree is resolved; usable inside other skills; adapted from an MIT-licensed upstream (credit in its `metadata`).
- `.agents/skills/grill-me/SKILL.md` - named entry point that starts a `grilling` session; requires `grilling` installed beside it; adapted from the same upstream.
- `.agents/skills/teach/SKILL.md` - multi-session teaching in the current directory as a stateful workspace (mission, lessons, reference sheets, learning records), with pedagogy, record keeping and the four file formats in its `references/`; adapted from the same MIT-licensed upstream.
- `.agents/skills/codebase-design/SKILL.md` - deep-module vocabulary (module, interface, depth, seam, adapter, leverage, locality) and principles, with testability, deepening and design-it-twice procedures in its `references/`; adapted from the same MIT-licensed upstream. Overlaps `check-code-quality` on design complexity and defers to it for reviews.
- `.agents/skills/domain-modeling/SKILL.md` - Clarifies domain language and maintains a glossary only where enabled. Adapted from mattpocock/skills (MIT).
- `.agents/skills/grill-with-docs/SKILL.md` - Combines grilling, domain-modeling and record-decision in a design interview. Adapted from mattpocock/skills (MIT).
- `.agents/skills/to-spec/SKILL.md` - Writes a provisional local specification in `docs/experiment/<idea>/SPEC.md`. Adapted from mattpocock/skills (MIT).
- `.agents/skills/to-tickets/SKILL.md` - Plans vertical slices in one local TICKETS.md beside the experiment spec. Adapted from mattpocock/skills (MIT).
- `.agents/skills/record-decision/SKILL.md` - Records confirmed choices and retires accepted local experiments after preserving their conclusions.
- `.agents/skills/retro/SKILL.md` - retrospective on a coding session that proposes environment improvements (navigation pointers, automated checks, coding standards, steering files, tooling, information access) and edits nothing until the user picks; requires `writing-for-agents`; adapted from the same MIT-licensed upstream.
- `.agents/skills/improve-codebase-architecture/SKILL.md` - scans a codebase for deepening opportunities, presents them as an HTML report in the OS temp directory (spec in its `references/`), then grills the chosen candidate; requires `codebase-design`, `grilling`, `domain-modeling` and `record-decision`; adapted from the same MIT-licensed upstream.
- `.agents/skills/explore-codebase/SKILL.md` - builds a source-grounded model of a repository or subsystem and traces one representative execution flow, then presents it as a read-only interactive HTML walkthrough in the OS temp directory (spec in its `references/`); standalone, not referenced by an agent.
- `.agents/skills/review-csharp/SKILL.md` — C# / .NET review guidelines.
- `.agents/skills/review-rust/SKILL.md` — Rust review guidelines.

## Docs

- `docs/skill-authoring-guide.md` - how to decide whether you need a skill, write it, ship it, and test it.
- `docs/templates/skill-template.md` - copy-to-start `SKILL.md` skeleton, with every section marked required, recommended or optional. Copy it to `.agents/skills/<your-skill-name>/SKILL.md` and check the result with `.agents/skills/agent-skill-review`.
- `docs/custom-agent-authoring-guide.md` - how to decide whether you need an agent, write the frontmatter, description and body, bound its tools, ship and test it.
- `docs/templates/custom-agent-template.md` - copy-to-start `*.agent.md` skeleton. Copy it to `.agents/<your-agent-name>/<your-agent-name>.agent.md` and check the result with `.agents/skills/custom-agent-review`.
- `docs/agents-md-authoring-guide.md` - what belongs in an `AGENTS.md`, the line budget, section order, hierarchy and tool bridging.
- `docs/templates/agents-template.md` - copy-to-start `AGENTS.md` skeleton.
- `docs/memory-file-management-strategies.md` - tiering, promotion, consolidation, splitting and expiry strategies for keeping memory files small; the `edit-memory-file` skill carries the condensed procedure.
