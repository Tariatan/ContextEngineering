# Changelog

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
