# Phase 0 Interview Script

Goal: learn whether target users understand, need, trust, and would pay for `aioco`.

Timebox:

```txt
25-35 minutes per interview
```

Do not pitch hard. Ask for stories, pain, and concrete usage.

## Interview metadata

```txt
Interview ID:
Date:
Interviewer:
Participant role:
Participant segment:
Hermes user? yes/no
CLI comfort: low/medium/high
Consent to quote anonymously: yes/no
```

## Opening

Script:

```txt
I'm validating aioco, a terminal-native multi-agent orchestration tool built on Hermes.
It takes one business/product/engineering goal, routes it through role-based agents, audits outputs, and returns a decision document.
I am not selling today. I need honest feedback, especially reasons you would not use it.
```

## Background questions

1. What kind of planning or decision tasks do you do repeatedly?
2. How do you use AI tools today for work decisions?
3. Do you already use Hermes, Claude Code, Codex, Cursor, CrewAI, LangChain, or similar?
4. What workflows do you still do manually because AI output is too weak or untrusted?
5. How comfortable are you with CLI tools?

## Pain discovery

Ask:

1. Tell me about the last time you had to decide a product/engineering/business direction.
2. Who was involved?
3. What information was missing?
4. How long did it take?
5. What would have made it faster or safer?
6. What part would you delegate to agents if you trusted them?

Look for:

```txt
repeated planning pain
decision bottlenecks
solo founder overload
need for structured critique
audit/trust concern
```

## Demo setup

Show or ask user to run:

```bash
curl -fsSL https://raw.githubusercontent.com/FirmanWahyudi007/orchestra-hermes/main/install-online.sh | bash
aioco init demo-company
cd demo-company
AI_COMPANY_FAKE_AGENTS=true aioco intake "Decide launch plan for a CLI beta" --fake-run
aioco dashboard
```

If user has Hermes configured, optionally run real:

```bash
aioco intake "Decide launch plan for a CLI beta" --run
```

## Comprehension questions after demo

Ask without explaining again:

1. What do you think aioco does?
2. Who do you think this is for?
3. What would you use it for first?
4. What seems confusing?
5. What seems risky?

Score clarity:

```txt
0 = cannot explain
1 = partially understands
2 = clearly explains: Hermes-based multi-agent decision workflow CLI
```

## Value questions

1. Would this save you time? Where exactly?
2. Would this improve decision quality? Why or why not?
3. Which agent roles matter most?
4. Which agent roles feel unnecessary?
5. Would you trust the CEO final output? What would it need to earn trust?
6. Would memory approval make you more comfortable?
7. What output format would you actually use? Markdown, dashboard, JSON, GitHub issue, PRD?

## Willingness-to-pay questions

Ask after value discussion:

1. If this worked reliably, would you use it weekly?
2. Would you pay for it as an individual developer?
3. Which model feels right?
   - free OSS
   - paid support
   - open-core
   - hosted team version
   - one-time license
4. What price would be obviously too high?
5. What price would be fair?
6. Would you sponsor development before GA?

Classify payment intent:

```txt
0 = no use / no pay
1 = use free only
2 = maybe pay if improved
3 = clear pay/sponsor intent
```

## Objection questions

1. What would stop you from installing this?
2. What would stop you from using real agents instead of fake mode?
3. What security/privacy concern do you have?
4. What would make this feel like toy software?
5. What would make this production-grade?
6. Do you need a web UI before CLI?
7. What docs are missing?

## Feature ranking

Ask user to pick top 3:

```txt
PyPI install
better doctor/preflight
structured error codes
JSON output
GitHub issue export
web dashboard auto-refresh
role customization
company memory approval UI
local-only mode docs
multi-project workspace support
cost/token reporting
```

## Closing ask

1. Can I send you beta.2 next week?
2. Would you run one real task and send output quality score?
3. Can you introduce 1-2 similar users?
4. Can I quote your feedback anonymously?

## Interview summary template

```txt
# Interview <ID>

Participant:
Segment:
CLI comfort:
Hermes user:

## Pain

## Current workflow

## Demo outcome

Setup success: yes/no
Understood value: 0/1/2
CLI fit: 0/1/2
Output usefulness: 0-10
Payment intent: 0/1/2/3

## Top objections

## Top requested features

## Quotes

## Follow-up

Decision signal: strong positive / weak positive / neutral / negative
```
