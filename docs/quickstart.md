# AI Company OS Quickstart

AI Company OS is not a computer operating system. It is a terminal-native multi-agent orchestration tool. Outputs are decision support and require human review.

## Install

Online install, no clone needed:

```bash
curl -fsSL https://raw.githubusercontent.com/FirmanWahyudi007/ai-company-agents/main/install-online.sh | bash
```

From cloned repo:

```bash
./install.sh
```

If `aioco` is not found:

```bash
export PATH="$HOME/.local/bin:$PATH"
```

## Create workspace

```bash
aioco init my-company
cd my-company
```

## Check environment

```bash
aioco doctor
```

Warnings about `aioco secure` or `aioco license-audit` are normal for a fresh workspace.

## First safe run

No model/API tokens used:

```bash
AI_COMPANY_FAKE_AGENTS=true aioco intake "Decide launch plan" --fake-run
aioco status
aioco dashboard
```

Open:

```txt
.ai-company/dashboard/index.html
```

## Real run

After Hermes credentials are configured, verify model readiness:

```bash
aioco model status
aioco model test
```

Then run:

```bash
aioco intake "Decide first product launch plan for aioco" --run
```

See `docs/model-and-token-setup.md` for token and credential safety.

## Approve memory

CEO output becomes draft memory first:

```bash
aioco memory list
aioco memory approve YYYYMMDD-001
```

Only approved memory is injected into future prompts.

## Verify install

```bash
aioco test
```
