# Phase 0 Validation Plan

Goal: decide if AI Company OS / `aioco` should advance from beta to GA planning.

This phase validates demand before expensive engineering, legal, packaging, billing, or launch work.

## Decision

Current CEO decision:

```txt
GA/stable release plan is blocked until validation evidence exists.
Ship v0.2.0-beta.2 only if it improves signal collection.
```

## Duration

```txt
1-2 weeks
```

## Budget

```txt
$0 cash budget
```

Allowed cost:

```txt
founder time
existing Hermes setup
existing GitHub repo
existing Tailscale/local machine
```

Not allowed:

```txt
paid ads
billing infra
legal spend
cloud spend
GA launch campaign
```

## Hypotheses

| ID | Hypothesis | Pass signal | Fail signal |
|----|------------|-------------|-------------|
| H1 | Developers want terminal-native multi-agent decision workflows. | Users describe painful recurring decision/review work. | Users see it as novelty only. |
| H2 | Hermes users understand `aioco` as higher-level orchestration. | Users can explain value in their own words after demo. | Users confuse it with OS, chatbot, or generic agent demo. |
| H3 | CLI-first is acceptable for initial users. | Users can run `curl | bash`, `aioco init`, fake run. | Users demand web UI before trying. |
| H4 | Output quality beats manual solo planning for selected tasks. | User says they would keep/use >= 6/10 outputs. | User rewrites most outputs or distrusts result. |
| H5 | Willingness to pay exists. | >= 3/10 interviewees say they would pay or sponsor. | < 3/10 show payment intent. |

## Required evidence

Before GA planning, collect:

```txt
5-10 user interviews
10 diverse aioco task runs
1 competitor matrix
1 validated ICP statement
1 positioning statement
1 budget ceiling decision
1 go/no-go scorecard
```

## Target interviewees

Priority order:

1. Existing Hermes CLI users.
2. Individual developers running local agents.
3. Solo founders / indie hackers making product decisions.
4. Small agency owners using AI for planning/delivery.
5. DevOps/ML engineers automating review workflows.

Avoid in Phase 0:

```txt
enterprise buyers
non-technical managers
people who will not use CLI
```

## Validation tasks to run through aioco

Run at least 10 briefs:

1. Decide launch plan for small CLI tool.
2. Review security risks of local AI agent workflow.
3. Price open-source devtool with optional paid support.
4. Decide whether to build web UI or stay CLI.
5. Evaluate feature backlog for next 2-week sprint.
6. Create go/no-go for GitHub public release.
7. Compare 3 distribution channels.
8. Plan user onboarding for technical beta testers.
9. Audit README for misleading claims.
10. Decide whether to add telemetry, default no.

Command template:

```bash
aioco intake "<brief>" --run
aioco dashboard
aioco memory approve <task-id> # only if human agrees
```

## Success gates

Proceed to Phase 1 only if all pass:

| Gate | Requirement |
|------|-------------|
| Demand | >= 3/10 interviewees say they would pay, sponsor, or use weekly. |
| Clarity | >= 7/10 can explain `aioco` value after short demo. |
| CLI fit | >= 6/10 can complete fake run without help after quickstart. |
| Output quality | >= 6/10 task outputs rated useful by target users. |
| Positioning | One clear ICP + one-sentence positioning approved. |
| Risk | No critical unmitigated security/legal issue for beta. |

## Fail gates

Stop or pivot if any occurs:

```txt
0-2/10 payment intent
most users require web UI before trying
users cannot explain value
outputs are generic/untrusted
setup fails repeatedly on clean machine
```

## Phase 0 deliverables

Create:

```txt
docs/phase-0-interview-script.md
docs/validation-scorecard.md
docs/v0.2.0-beta.2-backlog.md
.ai-company/outputs/<task-id>/ summaries
```

## Final Phase 0 decision format

Use this exact format:

```txt
Decision: PROCEED / EXTEND / PIVOT / STOP
Evidence summary:
- Interviews:
- Payment intent:
- CLI setup success:
- Output usefulness:
- Top objections:
- Recommended next release:
CEO decision:
```
