## Agent skills

### Issue tracker

Issues live in [GitHub Issues](https://github.com/rvduuren/peaceCorner/issues) for `rvduuren/peaceCorner`. See `docs/agents/issue-tracker.md`.

### Triage labels

Default mattpocock/skills vocabulary (`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`). See `docs/agents/triage-labels.md`.

### Domain docs

Single-context layout: root `GLOSSARY.md` and `docs/adr/`. See `docs/agents/domain.md`.

Static build: `compose.yaml`, `scripts/verify-static-output.sh`; decisions in ADR-0002–0003.

CI: `.github/workflows/release-line.yml` (ADR-0001); `.github/workflows/preview-line.yml` (ADR-0004).