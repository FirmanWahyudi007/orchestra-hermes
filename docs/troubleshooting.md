# Troubleshooting

## `aioco: command not found`

Run installer again:

```bash
cd /home/vibecode/ai-company
./install.sh
```

Or add PATH:

```bash
export PATH="$HOME/.local/bin:$PATH"
```

## `No active credentials for provider`

Hermes profile config missing or provider not authenticated.

Check:

```bash
aioco doctor
```

Do not paste API keys into task briefs, logs, or memory files.

## Browser install fails on ARM64

Chrome for Testing may not provide Linux ARM64 builds. Use system Chromium:

```bash
sudo apt install chromium-browser
```

Then verify:

```bash
aioco doctor
```

## Dashboard file works but browser `file://` fails

Use HTTP serve:

```bash
aioco dashboard serve 8123 127.0.0.1
```

Open:

```txt
http://127.0.0.1:8123
```

## Real run asks for approval

Default is auto-approval. If you set this, prompt returns:

```bash
AI_COMPANY_AUTO_APPROVE=false aioco run .ai-company/tasks/YYYYMMDD-001.md
```

Use default:

```bash
unset AI_COMPANY_AUTO_APPROVE
```

## License audit flags many UNKNOWN packages

Default audit is project-scoped:

```bash
aioco license-audit
```

Host diagnostic scan can flag unrelated packages:

```bash
aioco license-audit --environment
```

Use diagnostic output only for environment review, not release blocking.

## Memory not injected

Only approved memory is injected:

```bash
aioco memory list
aioco memory approve TASK_ID
```

Approved files live here:

```txt
.ai-company/company-memory/approved/
```
