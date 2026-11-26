# DRAFT — BUG-003 for chaligula-qa (not yet added anywhere)

Prepared 2026-11-26 ~16:40 WIB by the proactivity research run.
Nothing in chaligula-qa or its published repo was changed.
Tegar only needs to say yes, and the entry can then be added to the
Bug Report sheet of test-cases.xlsx and to the README's bug list.

## Why this number

The run-003 report calls the leak its own "BUG-001", but chaligula-qa
already uses BUG-001 for the over-stock HTTP 500 and BUG-002 for the
placeholder images. Copying the agent's label would create two
different BUG-001s. The next free ID in chaligula-qa numbering is
BUG-003.

## Entry (written in the portfolio's own style)

- ID: BUG-003
- Severity: High
- Status: Open
- Found by: AI Web Tester Agent, run-003, 2026-11-26
- Title: Dashboard first render briefly shows other customers' orders

Summary: I registered a brand new account that had never ordered
anything, opened its dashboard, and the first render showed orders
that belonged to other customers. After a reload the dashboard was
correct and showed no orders. I saw this twice in one clean browser
session, with two different sets of other people's orders.

Steps to reproduce:
1. Register a new customer account, or sign in as a customer with an
   empty order history, in a clean browser session.
2. Open the dashboard and watch the first render before doing
   anything else.

Expected: the dashboard only ever shows the signed-in account's own
orders. An account with no orders sees an empty history from the
first moment.

Actual: the first dashboard render briefly shows orders from other
accounts, then the correct per-user data replaces it.
- First time, it showed the order another test account had just
  placed: CHG-MWX0RZAI-5171 (Crimson Signet Ring, Rp415.000).
- Second time, after signing out and back in, it briefly showed 4
  orders from 25 Nov 2026, including one PAID order:
  CHG-MWV5GGWP-8715 (PAID, Crimson Signet Ring, Rp415.000),
  CHG-MWV5GG6G-8600, CHG-MWV5GGT6-8631, CHG-MWV5G0F3-8677.
- After a reload the dashboard settled to "No orders yet" (0 orders).

What I checked: I called GET /api/orders/my with the new account's
own token and it returned an empty list, so the API scopes orders
correctly per account. The leak is in the dashboard's first render,
not in the API. How long the wrong data stays visible varies, and
the mechanism behind it (cache, shared state, or placeholder data)
is not proven yet. Only the behaviour is confirmed.

## Where it goes when approved

1. Bug Report sheet in chaligula-qa/test-cases.xlsx: one new row,
   appended at the first empty row of the ID column (the workbook
   lesson: pre-formatted empty rows make max_row unreliable, and
   rows must stay contiguous from row 5).
2. README.md bug list: add BUG-003 (High) after BUG-002, and update
   the "Still open" line to include BUG-003.
3. No code fix is included in this draft. The fix needs the
   dashboard code investigated first, because the mechanism is
   unproven.

## Evidence

- Full report: ~/workspace/ai-web-tester-agent/reports/run-003-chaligula-verify.md
  (Flows 3 and 4, Findings BUG-001 in that report's own numbering)
- Existing chaligula-qa numbering: ~/workspace/chaligula-qa/README.md
  lines 29-34 (BUG-001 over-stock 500 Medium, BUG-002 placeholder
  images Low, both still open)
