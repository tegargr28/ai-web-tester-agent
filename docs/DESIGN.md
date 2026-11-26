# AI Web Tester Agent - Design

## What this is

This project is an agent that tests web applications the way a junior QA
would on a first pass. I give it a target URL and a short test brief, it
opens the site in a real browser, walks the important flows step by step,
writes down everything it does and sees, and produces a report: which
flows passed, which failed, and a bug report for each problem it found.

It is my second AI project. The first one (QA Knowledge Platform) answers
questions over QA documents that already exist. This one goes one step
earlier in the chain: it helps produce the testing work itself. The two
connect, because the run reports this agent writes are documents, and
documents are exactly what the QA Knowledge Platform reads.

## What it is not

- It does not replace a human QA. It does a structured first pass and
  writes honest notes. Judgement calls, business logic checks, and
  anything that needs real product knowledge still belong to a person.
- It does not test mobile apps yet. Mobile is a later stage that needs an
  Android emulator on my laptop. That stage is designed on paper only
  and is not built.
- It does not invent results. If a page cannot be reached or a step
  cannot be done, the step is marked blocked, not passed.
- It does not test sites I have no right to test. See the safety rules
  below.

## How a run works

1. **Input.** A target URL plus a test brief: which flows to try, and
   which test accounts to use if the site provides demo accounts.
2. **Exploration.** The agent works through the brief one flow at a
   time. For each flow it performs the steps in a real browser, using
   both valid inputs (the happy path) and invalid ones (wrong password,
   empty fields, quantities that should not be accepted), because most
   bugs I have found in my portfolio work came from invalid inputs.
3. **Logging.** Every step is logged as it happens: the action taken and
   what the page actually showed in response. Screenshots are evidence
   where the tooling supports them.
4. **Findings.** Each problem becomes a bug report in the format I
   already use in my portfolio projects: title, preconditions, steps to
   reproduce, expected result, actual result, severity.
5. **Summary.** The run ends with a table of flows and their results
   (pass, fail, blocked) and a list of findings. Fail counts come from
   the log, not from memory.

## Testing apps that are not deployed yet

A target does not have to be live on the public internet, but the
agent does need a way to reach the running app:

- **Preview links.** Services like Netlify and Vercel create a
  temporary preview address for work in progress (I used Netlify
  deploy previews for my portfolio site before anything went to
  production). The agent tests the preview exactly like a live site.
  This is the simplest route and the one I use now.
- **Running on my own laptop.** An app running locally (localhost)
  during development can be tested by the Tahap 2 local runner,
  because it runs on the same machine. A cloud browser cannot reach
  my laptop's localhost on its own; a private network tool such as
  Tailscale can bridge that, and is a later option, not built yet.
- **No running app at all.** If the app is not running anywhere, there
  is nothing to click. What can still be tested at that point is the
  code itself: API tests against a locally started backend and unit
  tests, like the API test suites in my earlier projects. Browser
  testing starts once the app can run somewhere reachable.

## Architecture stages

### Tahap 1 - Agent-driven runs (current stage)

Muse drives a real browser session following the fixed protocol in
`protocol/TEST_PROTOCOL.md`, and the run report is written in the
template in `reports/RUN_TEMPLATE.md`. There is no custom code in this
stage. The value is the protocol itself: every run is done the same way,
logged the same way, and reported the same way, so runs can be compared.

### Tahap 2 - A small local runner

A Python program using Playwright that executes scripted flows without
Muse in the loop, taking a screenshot at every step. This makes runs
repeatable and cheap to re-run after a fix.

One honest blocker: local Chromium automation was previously blocked in
my sandbox environment by its egress proxy, while the same checks passed
in a manual browser session. So Tahap 2 starts with a proof step: a
single scripted browser run has to work in this environment before
anything else in this stage is built on top of it.

### Tahap 3 - AI-planned flows and an evaluation

An LLM reads the page and decides the next action, instead of following
a fixed script. Like my first project, this is bring-your-own-key: the
user plugs in their own provider and model, no key is bundled.

This stage also adds an evaluation, because an agent that "tests" is
only worth anything if it finds real bugs. The eval uses targets with
bugs I already know about:

- SauceDemo behaviours I documented in my own testing (for example the
  problem user's broken flows).
- Chaligula BUG-001: ordering a quantity far above stock returns
  HTTP 500 instead of a validation error.

The score is recall: out of the known bugs, how many did the agent find
again on its own. Misses get reported, not hidden.

## Safety rules

- Only test sites I own, or public demo sites that exist for testing:
  SauceDemo, the ParaBank demo, and my own Chaligula store.
- Demo and test accounts only. Never real people's accounts.
- No real payments, ever. Checkout flows stop before any real payment
  step, or use the site's own test mode.
- No destructive actions on real production services. If a flow could
  delete or damage real data, it is not run.
- Rate of use stays close to what a human tester would do.

## Connection to the QA Knowledge Platform

Each run produces a report in a stable format. Those reports can be
ingested by the QA Knowledge Platform (project 1) the same way my
ParaBank and Chaligula workbooks were, so later I can ask questions like
"what did the agent find on SauceDemo last run" and get an answer with
the run report as its source. The agent produces the documents, the
platform makes them searchable. Neither one claims the other's results.
