# AI Company OS (CLI Edition)

> AI Company OS is **not** a computer operating system. It is a terminal-native multi-agent orchestration tool for running structured business workflows with Hermes profiles. Outputs are decision support and require human review.

Multi-agent company operating process powered by Hermes profiles.

## Goal

Turn business goals into structured reviews, specialist recommendations, audited decisions, and execution-ready next actions.

## Agents

- `ceo` — strategy, delegation, final executive decision
- `coo` — operations, timeline, SOP, execution plan
- `cto` — engineering, architecture, security, technical feasibility
- `cfo` — cost, pricing, ROI, financial risk
- `cmo` — positioning, offer, channels, campaigns
- `product` — user problem, MVP scope, roadmap
- `legal` — compliance, privacy, legal/reputation risk
- `auditor` — contradiction, hallucination, actionability review

## Requirements

`aioco` requires Hermes Agent installed and configured first.

If Hermes Agent is not installed, install it from:

```txt
https://github.com/NousResearch/hermes-agent
```

Verify Hermes before installing/running `aioco`:

```bash
hermes --version
hermes doctor
```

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

If needed:

```bash
export PATH="$HOME/.local/bin:$PATH"
```

Uninstall symlink only:

```bash
./uninstall.sh
```

## Workspace quickstart

```bash
aioco init my-company
cd my-company
aioco doctor
aioco model status
AI_COMPANY_FAKE_AGENTS=true aioco intake "Decide launch plan" --fake-run
aioco status
aioco dashboard
aioco test
```

Runtime lives in current project:

```txt
.ai-company/
├── tasks/                  # task briefs
├── outputs/                # per-task agent outputs
├── logs/                   # raw logs/events
├── dashboard/              # generated static dashboard
└── company-memory/         # approved durable context
```

## MVP Workflow

1. Create task brief in `.ai-company/tasks/`.
2. Run specialist agents on the task.
3. Save each agent output under `.ai-company/outputs/<task-id>/`.
4. Run Auditor on collected outputs.
5. Run CEO to produce final decision using all findings.

## Commands

Initialize workspace:

```bash
aioco init my-company
```

CEO intake from one-line goal:

```bash
aioco intake "Decide whether to ship CLI MVP first"
aioco intake "Decide whether to ship CLI MVP first" --fake-run
aioco intake "Decide whether to ship CLI MVP first" --run
```

Fake smoke test without model/API tokens:

```bash
aioco smoke-test
```

Run all agents with status, retry, logs, memory injection, Auditor, and CEO final decision.

Real run auto-approves by default:

```bash
aioco run .ai-company/tasks/YYYYMMDD-001.md
```

Require manual approval gate when needed:

```bash
AI_COMPANY_AUTO_APPROVE=false aioco run .ai-company/tasks/YYYYMMDD-001.md
```

Equivalent lower-level command:

```bash
aioco run-task .ai-company/tasks/YYYYMMDD-001.md
```

Run specific agents:

```bash
aioco run-task .ai-company/tasks/YYYYMMDD-001.md cto cfo auditor ceo
```

Check model/token readiness for real runs:

```bash
aioco model status
aioco model sync
aioco model test
```

- `status` checks Hermes base config, provider/model marker, credential marker without printing secrets, profile sync, and real-run readiness.
- `sync` copies base Hermes config into all agent profiles.
- `test` runs one small CEO model call to verify real inference works.

Check task status:

```bash
aioco status
aioco status YYYYMMDD-001
```

Generate dashboard:

```bash
aioco dashboard
```

Serve dashboard locally:

```bash
aioco dashboard serve 8123
# open http://127.0.0.1:8123
```

Memory approval:

```bash
aioco memory list
aioco memory approve YYYYMMDD-001
aioco memory reject YYYYMMDD-001
```

Only `.ai-company/company-memory/approved/*.md` is injected into future prompts. CEO output first lands in `draft/`.

License audit before public release:

```bash
aioco license-audit
# diagnostic host scan only:
aioco license-audit --environment
```

Retry and error behavior:

```bash
AI_COMPANY_RETRIES=2 aioco run .ai-company/tasks/YYYYMMDD-001.md
AI_COMPANY_CONTINUE_ON_ERROR=true aioco run .ai-company/tasks/YYYYMMDD-001.md
```

Open agent directly:

```bash
cd agents/ceo
./run.sh
```

## Output

Each task creates:

```txt
.ai-company/outputs/<task-id>/
├── status.json          # machine-readable status tracker
├── summary.md           # human-readable run summary
├── product.md
├── cto.md
├── cfo.md
├── cmo.md
├── coo.md
├── legal.md
├── auditor.md
├── ceo-final.md
└── *.prompt.md          # exact prompts sent to each agent
```

Logs:

```txt
.ai-company/logs/<task-id>/
├── events.jsonl
├── product.log
├── cto.log
└── ...
```

Dashboard:

```txt
.ai-company/dashboard/index.html
.ai-company/dashboard/task-<task-id>.html
```

## Setup and release planning

- `docs/model-and-token-setup.md`
- `docs/v0.2.0-beta.2-backlog.md`

## Notes

- Profiles live in `~/.hermes/profiles/<agent>`.
- Agent folders contain symlinks to those profiles.
- `SOUL.md` is stored in both the agent folder and Hermes profile.
- Noninteractive runs use `profile chat -Q -q`.
