# Changelog

## 0.2.0-beta.2 - 2026-05-15

Second beta release.

### Added

- `aioco model status` to check Hermes config, provider/model marker, credential marker without printing secrets, profile sync, and real-run readiness.
- `aioco model sync` to copy base Hermes config into all agent profiles.
- `aioco model test` to verify one small real CEO model call works.
- Public model/token setup docs.
- Online installer URL updated to `ai-company-agents` repository.

### Changed

- Release package name changed to `ai-company-agents-<version>.tar.gz`.
- Runtime/private validation materials kept under ignored `.ai-company/outputs/private-phase-0/`.
- README quickstart now includes model readiness check.

### Security

- Model readiness commands never print credential values.
- Phase 0 validation plan, interview script, and scorecard removed from public docs.

## 0.1.0-beta.1 - 2026-05-15

Initial beta release.

### Added

- `aioco` CLI wrapper.
- Hermes role profiles: CEO, COO, CTO, CFO, CMO, Product, Legal/Risk, Auditor.
- `aioco init` workspace scaffold.
- `$PWD/.ai-company/` runtime layout.
- Fake-agent smoke mode.
- Real multi-agent run flow.
- Static dashboard generator/server.
- `aioco doctor` preflight checks.
- `aioco test` regression check.
- Project-scoped license audit.
- Credential safety scan.
- Memory approval flow.
- MIT license.

### Security

- Zero telemetry.
- Secrets must not be stored in prompts, logs, outputs, or memory.
- Provider credential values are never printed by doctor.
