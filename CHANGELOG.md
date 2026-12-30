# Changelog

## [2026.12.30.2]

### Changed

- `grill-me` and `grilling` 2.0.0 ask one question at a time, recommend an answer and wait for the reply before choosing the next question.

## [2026.12.30.1]

### Changed

- `explore-codebase` 1.1.0 renders one continuously scrollable walkthrough with living diagrams, a reader-driven behavior simulation, a configuration comparison, a clickable repository map and a closing mental model. Its HTML spec now defines the layout, visual style, interaction rules and acceptance checks.

## [2026.12.29.2]

### Removed

- `edit-memory-file` skill and `docs/memory-file-management-strategies.md` are retired without a deprecation window.

## [2026.12.29.1]

### Added

- `explore-codebase` skill explains a repository or subsystem as a read-only interactive HTML walkthrough. It traces one representative execution flow and anchors every claim to source.

### Changed

- `improve-codebase-architecture` now routes requests to explain a codebase to `explore-codebase`.

## [2026.12.26.1]

### Changed

- Global instructions now keep project deliverables in the repository and reserve Downloads for unrelated files. Cleanup preserves final deliverables and verification evidence.

## [2026.12.25.1]

### Changed

- Harness Generator now applies DRY and the five PROSE principles to both project types. It traces task paths, identifies duplicate instructions and checks that changing a policy requires editing one authoritative source.

## [2026.12.21.1]

### Changed

- Harness Generator now selects `software-harness` or `codeless-harness` by deliverable. Both share one review and approval process. The codeless workflow preserves evidence, supports dated strategy changes and allows trials to end without a decision.

## [2026.12.20.8]

### Changed

- Harness Generator and `check-changelog-versioning` now reserve `CHANGELOG.md` for software repositories with one non-test project. With multiple projects, each gets a named root changelog, including the main application.

## [2026.12.20.7]

### Added

- Harness Generator now defaults to one root CalVer changelog for content repositories and includes daily revision rules in generated `AGENTS.md` files. Software projects retain their existing changelog workflow.

## [2026.12.20.6]

### Changed

- ContextEngineering now uses dated CalVer revisions for completed changes. The latest heading defines the repository version. Agents and skills retain their own SemVer versions.

## [2026.12.20.5]

### Changed

- Harness Generator and `record-decision` now check whether the original constraint still applies. They flag expired constraints for reconsideration, ask about unclear rationale and report conflicts with confirmed intent as potential defects.

## [2026.12.20.4]

### Changed

- Harness Generator now places all project changelogs in the repository root. It defaults to `CHANGELOG.md` for the primary project and `CHANGELOG_<PROJECT>.md` for others.
- `check-changelog-versioning` now checks each affected non-test project's root changelog separately and flags changelogs in subdirectories.

## [2026.12.20.3]

### Added

- Harness Generator now creates missing changelogs for each non-test project after approval. It preserves existing changelogs and explains where to record changes in `AGENTS.md`.

## [2026.12.20.2]

### Changed

- Harness Generator now drafts `AGENTS.md` and `docs/DECISIONS.md` from local evidence. It treats glossaries and experiments as optional and consults legacy documentation during migration.

## [2026.12.20.1]

### Added

- Added `grill-with-docs`, `record-decision`, `to-spec` and `to-tickets` for design interviews, confirmed decisions and local experiments.

### Changed

- `domain-modeling` now respects optional glossaries. Architecture reviews use `record-decision` to preserve significant choices in a single decision log.
