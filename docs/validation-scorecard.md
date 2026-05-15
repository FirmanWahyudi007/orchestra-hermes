# Phase 0 Validation Scorecard

Use this scorecard after 5-10 interviews and 10 task runs.

## Summary

```txt
Validation period:
Interviews completed:
Task runs completed:
Decision: PROCEED / EXTEND / PIVOT / STOP
```

## Interview scoring

| ID | Segment | Hermes user | CLI comfort | Setup success | Clarity 0-2 | CLI fit 0-2 | Output useful 0-10 | Payment intent 0-3 | Signal |
|----|---------|-------------|-------------|---------------|-------------|-------------|--------------------|--------------------|--------|
| I01 | | | | | | | | | |
| I02 | | | | | | | | | |
| I03 | | | | | | | | | |
| I04 | | | | | | | | | |
| I05 | | | | | | | | | |
| I06 | | | | | | | | | |
| I07 | | | | | | | | | |
| I08 | | | | | | | | | |
| I09 | | | | | | | | | |
| I10 | | | | | | | | | |

Scoring definitions:

```txt
Clarity:
0 cannot explain
1 partially understands
2 clearly explains aioco as Hermes-based multi-agent decision workflow CLI

CLI fit:
0 refuses CLI
1 can use CLI but wants UI soon
2 comfortable with CLI-first

Payment intent:
0 no use/no pay
1 use free only
2 maybe pay if improved
3 clear pay/sponsor intent
```

## Task output scoring

Run 10 realistic briefs through `aioco`.

| Task | Brief | Real/fake | Output useful 0-10 | Would use? yes/no | Main issue | Link/path |
|------|-------|-----------|--------------------|-------------------|------------|-----------|
| T01 | | | | | | |
| T02 | | | | | | |
| T03 | | | | | | |
| T04 | | | | | | |
| T05 | | | | | | |
| T06 | | | | | | |
| T07 | | | | | | |
| T08 | | | | | | |
| T09 | | | | | | |
| T10 | | | | | | |

## Quantitative gates

| Gate | Formula | Pass threshold | Actual | Pass? |
|------|---------|----------------|--------|-------|
| Demand | users with payment intent >= 2 | >= 3/10 | | |
| Weekly use | users who say would use weekly | >= 3/10 | | |
| Clarity | users with clarity = 2 | >= 7/10 | | |
| CLI fit | users with CLI fit >= 1 | >= 6/10 | | |
| Setup | successful fake run installs | >= 7/10 | | |
| Output quality | task outputs rated >= 6 | >= 6/10 | | |
| Security | critical unresolved concerns | 0 | | |

## Qualitative themes

### Strong positive signals

```txt
-
-
-
```

### Strong negative signals

```txt
-
-
-
```

### Top objections

| Objection | Count | Severity | Proposed response |
|-----------|-------|----------|-------------------|
| | | | |
| | | | |
| | | | |

### Most requested features

| Feature | Count | Release target |
|---------|-------|----------------|
| | | |
| | | |
| | | |

## Competitor positioning

| Alternative | User already uses? | Strength | Weakness | aioco differentiation |
|-------------|--------------------|----------|----------|-----------------------|
| Manual prompting | | | | |
| Claude/Codex/Cursor | | | | |
| CrewAI | | | | |
| LangChain/LangGraph | | | | |
| AutoGPT-style agents | | | | |
| Custom scripts | | | | |

## ICP decision

Fill after interviews:

```txt
Primary ICP:
Secondary ICP:
Non-ICP:
Most painful use case:
Most common objection:
```

## Positioning decision

One sentence:

```txt
aioco is ____________________________________________ for ____________________________________________ who need ____________________________________________.
```

Recommended current positioning:

```txt
aioco is a Hermes-based multi-agent decision workflow CLI for individual developers and solo builders who need structured product, engineering, finance, marketing, operations, legal, and audit review from one task brief.
```

## Final decision rubric

### PROCEED to Phase 1 if

```txt
payment intent >= 3/10
clarity >= 7/10
setup success >= 7/10
output quality pass >= 6/10
no critical security/legal issue
```

### EXTEND Phase 0 if

```txt
signals mixed
interviews fewer than 5
setup issues fixable
positioning unclear but interest exists
```

### PIVOT if

```txt
users want web/team workflow, not CLI
most value is in one role only
Hermes dependency blocks adoption
```

### STOP if

```txt
no repeated pain
no payment intent
outputs considered generic/untrusted
setup fails for most users
```

## Final report template

```txt
Decision:
Evidence:
Interview count:
Payment intent:
Output quality:
Top ICP:
Top use case:
Top blockers:
Recommended next release:
CEO decision:
```
