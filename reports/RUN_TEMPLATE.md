# Run Report - <site name>

## Run header

- Target: <site name> (<URL>)
- Date and time: <YYYY-MM-DD HH:MM, timezone>
- Environment: <browser and session notes>
- Brief: <flows requested, source of the brief>
- Accounts used: <demo/test account names, no passwords>
- Protocol: protocol/TEST_PROTOCOL.md

## Flows

| # | Flow | Result | Notes |
|---|------|--------|-------|
| 1 | <flow name> | Pass / Fail / Blocked | <one line, from the step log> |

## Step log

### Flow 1 - <flow name>

1. <action taken> -> <what the page showed>
2. ...

## Findings

### BUG-001 - <short title>

- Preconditions: <state needed before the steps>
- Steps:
  1. <step>
  2. <step>
- Expected: <what should happen>
- Actual: <what happened>
- Severity: <Critical / High / Medium / Low>

## Limitations

- <what was not tested, what was blocked, and why>
- <anything the agent could not judge>
