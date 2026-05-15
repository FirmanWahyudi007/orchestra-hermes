# Release Notes — 0.2.0-beta.2

AI Company OS / `aioco` second beta focuses on safer real-run readiness and correct public install path.

## Highlights

- New `aioco model` command group for model/token readiness.
- Online installer now uses the new repository URL: `ai-company-agents`.
- README quickstart now includes model readiness check.
- Release package name is now `ai-company-agents-<version>.tar.gz`.
- Private validation materials are kept out of public docs under ignored `.ai-company/outputs/private-phase-0/`.

## Install

Online install, no clone needed:

```bash
curl -fsSL https://raw.githubusercontent.com/FirmanWahyudi007/ai-company-agents/main/install-online.sh | bash
```

From cloned repo:

```bash
./install.sh
```

Check version:

```bash
aioco version
```

Expected:

```txt
0.2.0-beta.2
```

## First run

```bash
aioco init my-company
cd my-company
aioco doctor
aioco model status
AI_COMPANY_FAKE_AGENTS=true aioco intake "Decide launch plan" --fake-run
aioco dashboard
```

## Model readiness commands

```bash
aioco model status
aioco model sync
aioco model test
```

- `status` checks Hermes base config, provider/model marker, credential marker without printing secrets, profile sync, and real-run readiness.
- `sync` copies base Hermes config into all agent profiles.
- `test` runs one small CEO model call to verify real inference works.

## Real run

```bash
aioco intake "Decide first product launch plan" --run
```

Real run may spend model/API tokens through Hermes profiles.

## Known limits

- Not a legal/financial authority.
- Output quality depends on configured model/provider.
- No hosted SaaS dashboard yet.
- Package manager install not published yet.

## Verification

```bash
aioco test
```

Expected:

```txt
AIOCO_TEST_OK
```
