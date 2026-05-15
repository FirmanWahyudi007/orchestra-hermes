# Changelog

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
