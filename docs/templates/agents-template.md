<!--
HOW TO USE:
- Copy to [root-of-project]/AGENTS.md, or to [sub-directory]/AGENTS.md for a directory-level instruction file.
- Replace the [UNIT/REPOSITORY/DOMAIN NAME] placeholder.
- Delete every section or line marked OPTIONAL that you don't need; follow the rule stated next to anything marked REQUIRED or RECOMMENDED instead of deleting it outright.
- Delete every HTML comment, including this one.
- Keep the finished file under 40 to 50 lines (blank lines count).
- Keep this file scoped to one clear domain or file pattern.
- Keep the sections in the order below.
- For more info see ../agents-md-authoring-guide.md.
-->

# [UNIT/REPOSITORY/DOMAIN NAME] Development Instructions

<!-- The next line is REQUIRED for directory-level files that should extend their parent (see §4.3); delete the line entirely for root-level files or ones that intentionally replace the parent. -->
> Before making any change here, read [`AGENTS.md`](../AGENTS.md) and follow its rules together with the ones below; this file does not replace it.

## Core Principles & Safety Boundaries <!-- RECOMMENDED: this is where prohibitions belong, what the agent MUST NOT do; omit only if this repo has none to state. -->

## Architecture & Design Patterns <!-- OPTIONAL: include only project-specific constraints. -->

## Coding & Error Handling Standards <!-- OPTIONAL: mandatory exception classes, logging wrappers, serialization rules; omit if this repo has none to state. -->

## Development & Workflow Conventions <!-- OPTIONAL: workspace CLI shortcuts, git commit styles, PR title formatting; omit if none of these are worth stating. -->

## Testing & Quality Gates <!-- OPTIONAL: coverage thresholds, fixture base classes, the commands to run before submitting a pull request; omit if none apply. -->

<!-- REQUIRED at the root. Omit in directory files that inherit the root. Adapt paths and name available skills only. -->
## Project Documentation
<!-- Select the matching project rules below. Preserve explicit repository conventions. -->
- Content repositories use one root `CHANGELOG.md`. The latest `## [YYYY.MM.DD.N]` heading defines the version. Use the local completion date and increment the highest daily counter, starting at 1. Group related edits into one revision per meaningful completed change. Skip cosmetic edits. Use Keep a Changelog categories, newest first, without Unreleased.
- Software repositories use `README.md` for setup and usage. Protect agreed behavior with tests. Keep all changelogs in the repository root. Record notable changes in each affected non-test project’s own file. Count all non-test projects in the repository. For one, use `CHANGELOG.md`. For two or more, use `CHANGELOG_<PROJECT>.md` for every project, including the main application.
- Read relevant [decisions](docs/DECISIONS.md) before changing established practices. Check the original constraints. Preserve earlier reasoning and IDs.
- For software, capture confirmed trade-offs that are surprising and costly to reverse.
- For personal and knowledge projects, identify authoritative records and who may edit them. Date significant choices, explain the trade-off and record reconsideration conditions. Retire a choice with its reason when circumstances change.
- Use an existing glossary for domain terms. Create `docs/GLOSSARY.md` only on explicit request.
- For an optional investigation, capture the question and acceptance and rejection criteria in `docs/experiment/<idea>/SPEC.md`. Add a sibling `TICKETS.md` only when independently verifiable slices and their dependencies help.
- Preserve confirmed outcomes in the appropriate record. A trial may end without a new decision. Retire only that experiment after preserving evidence, resolving open work and checking references.
