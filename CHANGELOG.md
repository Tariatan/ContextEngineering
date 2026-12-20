# Changelog

## [Unreleased]

### Added

- Harness Generator now creates missing changelogs for each non-test project after approval. It preserves existing changelogs and explains where to record changes in `AGENTS.md`.

### Changed

- Harness Generator now places all project changelogs in the repository root. It defaults to `CHANGELOG.md` for the primary project and `CHANGELOG_<PROJECT>.md` for others.
- `check-changelog-versioning` now checks each affected non-test project's root changelog separately and flags changelogs in subdirectories.
