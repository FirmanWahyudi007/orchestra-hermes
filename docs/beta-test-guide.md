# AI Company OS Beta Test Guide

## Goal

Validate whether AI Company OS (CLI Edition) produces useful multi-agent decision support before building any web UI.

## Who should test

- Developers who use terminal tools.
- Founders/operators making product or technical decisions.
- Small teams that want structured AI review before execution.

## Setup

```bash
cd /home/vibecode/ai-company
aioco smoke-test
```

Expected result:

```txt
SMOKE_OK <task-id>
```

## Run a fake test without tokens

```bash
AI_COMPANY_FAKE_AGENTS=true aioco run shared/tasks/<task>.md
```

## Run a real task

```bash
aioco intake "Decide whether we should build feature X" 
aioco run shared/tasks/YYYYMMDD-001.md
```

Type `RUN` when approval prompt appears.

## Review output

```bash
aioco status YYYYMMDD-001
aioco dashboard serve 8123 100.108.168.76
```

Open:

```txt
http://100.108.168.76:8123
```

## Feedback questions

1. Did the CEO final decision help you decide faster?
2. Which agent output was most useful?
3. Which agent output was weak or generic?
4. Was the task brief format clear?
5. Would you run this 2+ times per week?
6. What would block you from using CLI-only?
7. Would a web dashboard change your answer?

## Success criteria

CLI MVP passes beta if:

- 3 of 5 testers produce one useful decision.
- 2 of 5 testers say they would use it weekly.
- No blocker bugs in `intake`, `run`, `status`, `dashboard`.
- CEO final output is actionable without extra explanation.

## Known limitations

- Real run depends on Hermes profile credentials.
- Agent runs are serial and can take several minutes.
- Outputs are decision support, not legal/financial approval.
- Dashboard is static HTML generated from local files.
