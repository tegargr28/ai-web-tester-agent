# AI Web Tester Agent

This is my second AI project. The idea came from my own QA work: most
of my testing time goes into opening the same kind of pages, trying the
same kind of flows, and writing down what happens. This project is an
agent that does that first pass for me. I give it the address of a web
app and a short brief, it opens the site in a browser, walks the flows,
logs every step, and writes the results up as a run report with bug
reports in the same format I use in my other projects.

My first AI project, the QA Knowledge Platform, answers questions over
QA documents. This one sits before it in the chain. The agent produces
testing documents, and those documents can later be fed into the
platform and asked about, with the run report as the source. I built
them as two projects on purpose, so each one has to stand on its own
results.

## Current stage

Tahap 1: agent-driven runs. There is no custom code yet. Muse drives a
real browser following the fixed protocol in protocol/TEST_PROTOCOL.md,
and each run is written up with reports/RUN_TEMPLATE.md. The design,
including the later stages (a local Playwright runner, then AI-planned
flows with an evaluation against bugs I already know), is in
docs/DESIGN.md.

Runs so far:

- Run 001, 26 November 2026, against SauceDemo: 8 flows, 7 passed and
  1 failed by design because it reproduced the planted problem_user
  defects (wrong product images and a sort control that does
  nothing). Known-bug recall was 2 of 2. Report:
  reports/run-001-saucedemo.md.
- Run 002, 26 November 2026, against my own live Chaligula store: 9
  flows, 7 passed, 1 failed, and 1 passed with findings. The agent
  was not told the bugs from my Chaligula QA work beforehand. It
  re-found the placeholder-image bug on its own, so known-bug recall
  through the UI was 1 of 2; the other known bug, the over-stock
  order returning HTTP 500, is API-only and a UI run cannot reach
  it. Report: reports/run-002-chaligula.md.
- Run 003, 26 November 2026, a verification run against the same
  store, settling the two things run 002 left open. The order
  history observation from run 002 is now confirmed as a real
  defect: from a clean session, a new account's dashboard briefly
  showed other accounts' orders on its first render, twice, while
  the API itself returned the correct empty list for that account.
  I rate it High, because a signed-in stranger should never see
  another customer's orders, even briefly. The over-stock bug was
  also re-tested directly through the API under the original
  test's conditions, and it still returns HTTP 500, so it is
  still open. Report: reports/run-003-chaligula-verify.md.

## Honest limits

- It only tests sites I own or public demo sites made for testing, with
  demo accounts, and it never makes a real payment.
- It does not replace a human tester. It does a structured first pass
  and reports exactly what it saw, including the steps it could not do.
- Mobile apps are not covered. That needs an Android emulator and is a
  later stage, designed but not built.
