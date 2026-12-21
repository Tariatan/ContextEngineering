---
name: software-harness
description: "Plans repository instructions, design decisions and project changelogs for software. Use when harness-generator selects software, or for 'draft the application harness' or 'migrate the solution AGENTS.md'. Do not use for knowledge workspaces (codeless-harness) or reviewing a release diff (check-changelog-versioning)."
metadata:
  version: 1.0.0
  status: active
  owner: ContextEngineering maintainers
  last-reviewed: 2026-12-21
  source-repository: https://github.com/Tariatan/ContextEngineering
  risk: low
---

# Software harness

## Critical

Return drafts and findings to `harness-generator`. The agent owns approval, writes and verification. Preserve the owner's existing rules and flag conflicting evidence.

## Scope

- Use for: applications, libraries, tools and independently shipped services.
- Not for: a content repository with supporting scripts.
- Prerequisites: the target inventory and scope from `harness-generator`.

## Instructions

1. **Inspect**: Read build definitions, CI, representative tests and existing operational guidance. Compare legacy memory, design descriptions and prior decisions with current code, tests and later releases. Expected: verified commands, ownership boundaries, safety constraints and unresolved discrepancies.
2. **Inventory**: Enumerate first-party projects using workspace membership, manifests and build definitions. Include applications and libraries. Exclude test projects using test flags, runners and project layout. A project containing some tests still qualifies. Skip dependency copies, build output and solution-only containers. Resolve ambiguous ownership before writing. Expected: a project list with test exclusions.
3. **Map**: Count all non-test projects in the repository. For one, use `CHANGELOG.md`. For two or more, use `CHANGELOG_<PROJECT>.md` for every project, including the main application. Count the full inventory even when only one project changed. Keep all files at the repository root. Use uppercase identifiers with underscores. Strip a shared namespace prefix from subprojects when the remaining name is unique. For example, Ariadna and Ariadna.Storage map to `CHANGELOG_ARIADNA.md` and `CHANGELOG_STORAGE.md`. Keep enough of the prefix to resolve collisions. Expected: one distinct root path per eligible project and no extra aggregate changelog.
4. **Reconcile**: Compare expected paths with existing ownership. For an old name or nested file, propose a history-preserving rename and reference updates for separate approval. Never create a duplicate, overwrite a destination or split a shared history by guesswork. Resolve unclear ownership before writing. Expected: existing files, pending migrations and genuinely missing files identified separately.
5. **Scaffold**: Use the format conventions from `check-changelog-versioning` when available. Its diff and version checks apply to later reviews. Leave existing changelogs untouched. For each missing file, follow the project's established format or start with the Keep a Changelog skeleton below. Expected: a draft per missing changelog.

```markdown
# Changelog

## [Unreleased]
```

6. **Check**: Leave the section empty. Skip history reconstruction, release entries and version bumps. Check proposed paths with `git check-ignore -v --no-index` when available. Expected: only missing files proposed, with no changelog for a test project.
7. **Document**: Draft README setup and usage pointers. Include relevant build, verification, compatibility and test rules in AGENTS.md. State the root naming rule, actual mapping and version dependencies. Follow established release practices or default to SemVer. Keep links valid until approved renames occur. Expected: actionable instructions with no routine memory or Technical Design Description maintenance.
8. **Decide**: Use `record-decision` for consequential, surprising trade-offs that are costly to reverse. Default to `# Design Decisions`. Compare the original rationale with current requirements. Flag expired assumptions and conflicts separately. Expected: supported decisions and open questions.
9. **Investigate**: For optional design investigations, use `to-spec` with observable acceptance and rejection criteria. Use `to-tickets` only for independently verifiable slices. Preserve confirmed consequential outcomes through `record-decision`. Expected: proposed investigations separated from accepted architecture.

## Examples

- A library with a test suite has one changelog for the library.
- A desktop application and its storage library each need a named changelog, even when only the library changes.

## Troubleshooting

If a manifest appears only in a fixture, verify workspace membership and release ownership before counting it.
