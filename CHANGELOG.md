# Changelog

## [Unreleased]

## 2026-12-30

### Fixed
- Text was sent to Confluence without HTML escaping.
- The model key was read from the wrong variable.
- The README showed commands that do not exist.

### Added
- First architecture decision record: generated runbooks are drafts.
- Security policy.

### Security
- GitHub Actions are pinned to commit hashes, and workflows run with read-only tokens unless a job needs more.
- The dependency lock file is committed, checked in CI and refreshed.

## [0.1.0] - 2026-04-12

### Added
- `generate` command — AI-generated runbooks from code and alerts
- `from-incident` command — runbooks from incident history
- `from-alerts` command — runbooks from alert definitions
- `export` command — export to Markdown or Confluence
- Fintech and manufacturing runbook templates
- Nightly agent workflow