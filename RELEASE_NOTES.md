# Release Notes — 0.1.0-beta.1

AI Company OS / `aioco` CLI MVP is ready for beta testing.

## What it does

Turns a business goal into structured multi-agent review:

1. Product scopes the problem.
2. CTO reviews technical plan.
3. CFO reviews cost/revenue.
4. CMO reviews market/launch.
5. COO reviews execution plan.
6. Legal/Risk reviews risk.
7. Auditor checks contradictions and gaps.
8. CEO gives final decision.

## Install

Online install, no clone needed:

```bash
curl -fsSL https://raw.githubusercontent.com/FirmanWahyudi007/ai-company-agents/main/install-online.sh | bash
```

From cloned repo:

```bash
./install.sh
```

## First run

```bash
aioco init my-company
cd my-company
aioco doctor
AI_COMPANY_FAKE_AGENTS=true aioco intake "Decide launch plan" --fake-run
aioco dashboard
```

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
