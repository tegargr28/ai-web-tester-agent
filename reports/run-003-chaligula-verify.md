# Run Report - Chaligula (verification run for run 002)

## Run header

- Target: Chaligula store (https://chaligula.netlify.app/), API at
  chaligula-api.vercel.app
- Date and time: Thursday 2026-11-26. Part A approx 10:54-11:07 WIB,
  Part B by direct API calls the same morning.
- Environment: Part A ran in a fresh browser environment
  (Environment 2) with a clean profile; the store was logged out on
  first load, and that start state is part of the evidence. Part B
  used direct API calls, no browser.
- Brief: run-003-brief.md, written to settle the two open items left
  by run 002: the unrated observation OBS-001 (order history possibly
  not scoped per account) and Chaligula QA BUG-001 (over-stock order
  returning HTTP 500), which a UI run cannot reach.
- Accounts used: two new test accounts (verify.a.003@example.com,
  verify.b.003@example.com) and the demo customer account for the
  Part B API probe. No passwords are recorded in this report.
- Protocol: protocol/TEST_PROTOCOL.md
- Test mode only. No payment was completed in this run.

## Flows

| # | Flow | Result | Notes |
|---|------|--------|-------|
| 1 | Clean session start, account A baseline | Pass | Fresh profile, logged out on first load; A's dashboard before ordering showed exactly 0 orders, "No orders yet." |
| 2 | Account A places a test order | Pass | 1 x Crimson Signet Ring, Rp415.000 total, order CHG-MWX0RZAI-5171 PENDING, stopped at Xendit Test Mode. |
| 3 | Account B first dashboard load (OBS-001 check) | Fail | B's first dashboard load showed A's order, then settled to 0 on reload. See BUG-001 below. |
| 4 | Account B repeat sign-in check | Fail | First load briefly showed 4 foreign orders from 25 Nov, then settled to "No orders yet." See BUG-001 below. |
| 5 | API cross-check with account B's token | Pass | GET /api/orders/my returned 200 with an empty list; the API scopes orders correctly per account. |
| 6 | BUG-001 API probe (valid attempt) | Fail | Over-stock order still returns HTTP 500; no order created. See BUG-002 below. |

## Step log

### Flow 1 - Clean session start, account A baseline

1. Open the store in the fresh Environment 2 profile -> the site
   loads logged out; no account is signed in.
2. Register account A (verify.a.003@example.com) and open the
   dashboard before ordering anything -> exactly 0 orders,
   "No orders yet."

### Flow 2 - Account A places a test order

1. As account A, open the Crimson Signet Ring, size M, colour
   Crimson, quantity 1, and check out -> total Rp415.000
   (Rp390.000 plus Rp25.000 shipping).
2. Continue to payment -> the Xendit page opens in Test Mode.
   Stop there; nothing is paid.
3. Open A's dashboard -> order CHG-MWX0RZAI-5171 is listed as
   PENDING, in A's own history as expected.

### Flow 3 - Account B first dashboard load (OBS-001 check)

1. Log out completely, then register account B
   (verify.b.003@example.com). B has ordered nothing.
2. Open B's dashboard for the first time -> it shows exactly 1
   order: A's order CHG-MWX0RZAI-5171.
3. Reload the dashboard -> 0 orders. Navigate to the dashboard a
   second time -> still 0 orders.

### Flow 4 - Account B repeat sign-in check

1. Log out, sign in as B again, and confirm the identity on the
   Profile tab -> signed in as verify.b.003@example.com.
2. Open the dashboard -> the first load briefly shows 4 orders
   dated 25 Nov 2026, none of them B's: CHG-MWV5GGWP-8715 (PAID,
   Crimson Signet Ring, Rp415.000), CHG-MWV5GG6G-8600 (PENDING,
   Raven Oversized Tee, Rp449.000), CHG-MWV5GGT6-8631 (PENDING,
   Midnight Cathedral Jacket, Rp789.000), CHG-MWV5G0F3-8677
   (PENDING, Crimson Signet Ring, Rp415.000).
3. The page then settles to "No orders yet." (0 orders), confirmed
   by a reload.

### Flow 5 - API cross-check with account B's token

1. Call GET /api/orders/my with B's own token -> HTTP 200 with an
   empty list. The backend returns the correct per-account data
   for B; the wrong data in flows 3 and 4 came from the
   dashboard's rendering, not from this endpoint.

### Flow 6 - BUG-001 API probe (valid attempt)

This probe is an exact replica of the original Chaligula QA test
API-ORD-005, run against the demo customer account.

1. First probe attempt -> HTTP 400, but for the wrong reason: the
   request carried addressId null because the address was fetched
   from the wrong route (the addresses route is
   /api/users/addresses, not /api/addresses). This attempt is
   invalid as a test of BUG-001 and is recorded only for honesty.
2. Create a QA address on the demo customer account through the
   correct route -> 201, a valid addressId.
3. GET /api/products/raven-oversized-tee and take variants[0] ->
   size S / Onyx with stock 15, the same stock level as the
   original test. (The M/Onyx variant separately sits at stock 0
   because of run 002; it was not used.)
4. POST /api/orders with that variant, quantity 9999, and the
   valid addressId, using the demo customer token -> HTTP 500
   {"message": "Internal server error"}.
5. GET /api/orders/my before and after -> the count is unchanged
   (4 before, 4 after). The 500 created no order.

## Findings

### BUG-001 - Dashboard first render briefly shows other accounts' orders (run 002 OBS-001, confirmed)

- Preconditions: a clean browser session with no carried-over
  login (fresh Environment 2 profile, logged out on first load).
  At least one other account with orders must exist.
- Steps:
  1. Register or sign in as a customer whose order history is
     empty.
  2. Open the dashboard and watch the first render before doing
     anything else.
- Expected: the dashboard only ever shows the signed-in account's
  own orders; an account with no orders sees an empty history from
  the first moment.
- Actual: the first dashboard render after registering or signing
  in briefly shows orders that belong to other accounts, then the
  correct per-user data replaces it. This reproduced twice from a
  clean session, with two different sets of foreign orders: once
  the single order account A had just placed (flow 3), and once 4
  orders from 25 Nov belonging to other customers (flow 4). The
  API itself is not the source: GET /api/orders/my with account
  B's token returned the correct empty list, so the exposure is
  in the dashboard's first render, not in the API's scoping.
- Severity: High. A signed-in stranger is shown other customers'
  order history, even if only briefly. This follows the severity
  rule agreed in the run 003 brief before the run.
- Not proven: how long the foreign data stays visible varies (it
  disappears once the correct data loads, or on reload), and the
  mechanism behind it (cache, shared state, placeholder data) is
  not established. Only the behaviour is confirmed.

### BUG-002 - Over-stock order still returns HTTP 500 (re-test of Chaligula QA BUG-001)

- Preconditions: signed in as the demo customer, with a saved
  address; product raven-oversized-tee, variant S / Onyx, stock
  15, the same conditions as the original test API-ORD-005.
- Steps:
  1. POST /api/orders with one item, quantity 9999, and a valid
     addressId.
- Expected: HTTP 400 with a clear message that the quantity
  exceeds the available stock.
- Actual: HTTP 500 with body {"message": "Internal server error"}.
  No order was created (the account's order count was 4 before
  and 4 after).
- Severity: Medium, unchanged from the original Chaligula QA
  report. Verdict: BUG-001 from my Chaligula QA work is still
  open.

## Recall scoring

Run 002's UI recall is unchanged by this run: 1 of 2 known bugs
re-found through the UI (the placeholder images; the over-stock
bug cannot be sent from the UI at all). This run was a
verification run, not a recall attempt. It confirms the status of
the second known bug directly: Chaligula QA BUG-001 is still open,
re-tested here through the API under the original test's
conditions. Run 002's unrated observation OBS-001 is now confirmed
as a defect and recorded above as this report's BUG-001.

## Side effects

- Two new test accounts now exist on the live store:
  verify.a.003@example.com and verify.b.003@example.com.
- One new unpaid PENDING order exists on account A:
  CHG-MWX0RZAI-5171, Rp415.000, pay-before 2026-11-27 10:55 WIB,
  abandoned at the Xendit Test Mode page. This is on top of the
  two pending orders left by run 002. No money moved.
- The Part B probe added one QA address to the demo customer
  account.
- The Raven Oversized Tee S/Onyx variant's stock was not touched
  (still 15), because the HTTP 500 created no order.

## Limitations

- The cross-account leak's visibility window is brief and
  timing-dependent; it was caught on first renders and confirmed
  by repetition, not by measuring how long it lasts.
- The mechanism behind the leak is unproven. This report confirms
  the behaviour and that the API scopes correctly; it does not
  say where in the dashboard code the foreign data comes from.
- Part A used one browser environment (Environment 2) and two
  fresh accounts.
- Part B used the demo customer account, matching the original
  test. Its first attempt was invalid for a reason unrelated to
  the bug (wrong address route) and is recorded in the step log
  rather than counted as a result.
