# Model and Token Setup

This guide prevents the common first-run failure:

```txt
No active credentials for provider
```

## Default rule

New users should start with fake mode.

```bash
aioco init my-company
cd my-company
aioco doctor
AI_COMPANY_FAKE_AGENTS=true aioco intake "Decide launch plan" --fake-run
```

Fake mode:

```txt
uses no model tokens
requires no API key
validates install, workspace, dashboard, memory, and output flow
```

Real mode:

```bash
aioco intake "Decide launch plan" --run
```

Real mode:

```txt
uses model/API calls
requires Hermes provider credentials
runs up to 8 agent profiles
```

## Check model status

```bash
aioco model status
```

Good output:

```txt
profiles synced: 8/8
real-run ready: yes
```

Bad output:

```txt
FAIL ceo: config missing
WARN cto: config differs
real-run ready: no
```

Fix:

```bash
aioco model sync
```

## Sync model config to all agents

`aioco` uses Hermes profiles:

```txt
~/.hermes/profiles/product
~/.hermes/profiles/cto
~/.hermes/profiles/cfo
~/.hermes/profiles/cmo
~/.hermes/profiles/coo
~/.hermes/profiles/legal
~/.hermes/profiles/auditor
~/.hermes/profiles/ceo
```

Each profile needs model/provider config.

Sync base Hermes config:

```bash
aioco model sync
```

This copies:

```txt
~/.hermes/config.yaml -> ~/.hermes/profiles/<agent>/config.yaml
```

Secrets are never printed by `aioco model status`.

## Test real model call

This uses one tiny real model call:

```bash
aioco model test
```

Expected:

```txt
MODEL_TEST_OK
```

Use different profile:

```bash
aioco model test --agent auditor
```

If it fails:

```bash
aioco model status
aioco model sync
aioco model test
```

## Token/call estimate

One normal real run calls these agents:

```txt
product
cto
cfo
cmo
coo
legal
auditor
ceo
```

Default max calls:

```txt
8 agents x 1 attempt = 8 calls
```

With one retry:

```txt
8 agents x 2 attempts = up to 16 calls
```

Current guardrails:

```bash
AI_COMPANY_RETRIES=0 aioco intake "..." --run
AI_COMPANY_RETRIES=1 aioco intake "..." --run
AI_COMPANY_AUTO_APPROVE=false aioco intake "..." --run
```

Recommended beta validation setting:

```bash
AI_COMPANY_RETRIES=0 aioco intake "real user brief" --run
```

Use fake mode for install demos:

```bash
AI_COMPANY_FAKE_AGENTS=true aioco intake "demo brief" --fake-run
```

## Cheap model recommendation

For beta validation, use one cheap/fast model for all profiles.

Recommended MVP policy:

```txt
same provider/model for all agents
low-cost fast model
no fallback complexity
```

Later policy:

```txt
specialists -> cheap fast model
auditor/ceo -> stronger model
```

Do not add this complexity before beta validation evidence exists.

## Troubleshooting

### `No active credentials for provider`

Cause:

```txt
Hermes provider key missing or profile config not synced.
```

Fix:

```bash
aioco model status
aioco model sync
aioco model test
```

### `agent command missing`

Cause:

```txt
agent wrapper command not installed or PATH missing.
```

Fix:

```bash
cd /home/vibecode/ai-company
./install.sh
aioco doctor
```

### `profile config missing`

Fix:

```bash
aioco model sync
```

### Want zero-token demo

Use:

```bash
AI_COMPANY_FAKE_AGENTS=true aioco intake "Decide launch plan" --fake-run
```

### Want manual confirmation before real run

Use:

```bash
AI_COMPANY_AUTO_APPROVE=false aioco intake "Decide launch plan" --run
```

## Preflight checklist before asking beta user to run real mode

```bash
aioco doctor
aioco model status
aioco model test
```

Only ask for real run when:

```txt
doctor has no FAIL
model status says real-run ready: yes
model test returns MODEL_TEST_OK
```
