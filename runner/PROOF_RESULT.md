# Tahap 2 proof result — local scripted browser in this sandbox

Date: 2026-11-26. Purpose: prove or disprove that a local Playwright +
Chromium runner can work in this sandbox before building the full
Tahap 2 runner (see docs/DESIGN.md).

## Environment

- Python 3.12.3, venv at runner/.venv
- Playwright 1.65.2 (pip install succeeded)
- Browser binaries present under ~/.cache/ms-playwright/:
  chromium-1255 and chromium_headless_shell-1255
  (`playwright install --only-shell chromium` completed with exit 0)

## What was tried, in order

1. **Launch + local render — WORKED.** Headless Chromium launched with
   no missing-library errors, opened a local data: page, read its
   title ("local-ok") and saved a screenshot (proof-local.png). The
   browser engine itself runs fine in this sandbox.
2. **proof.py against https://www.saucedemo.com/ — FAILED at
   navigation.** The browser launched and attempted the page load,
   then:
   `Page.goto: net::ERR_TUNNEL_CONNECTION_FAILED at https://www.saucedemo.com/`
   Login, product count and the inventory screenshot were never
   reached.
3. **Same run with the sandbox egress proxy passed explicitly to
   Playwright (server + credentials taken from the environment) —
   FAILED identically:** `net::ERR_TUNNEL_CONNECTION_FAILED`.
4. **Controls:** curl to https://www.saucedemo.com/ through the same
   proxy returns HTTP 200, so the site and the proxy path work for
   ordinary HTTP clients. No system chromium/chrome binary exists on
   this machine (`which chromium chromium-browser google-chrome`
   all empty), so the executable_path fallback has nothing to point
   at; it would face the same network path anyway.

## Verdict

**BLOCKED** — the browser installs and runs locally, but the sandbox's
egress proxy refuses the CONNECT tunnel from Chromium
(`net::ERR_TUNNEL_CONNECTION_FAILED`), exactly the blocker recorded
during the earlier Chaligula QA automation work. Until the sandbox
network policy changes, scripted local browser runs against live
sites cannot work here; Tahap 1 agent-driven runs through the
provided browser remain the working route, and a Playwright runner
would have to run on Tegar's own laptop (where no such proxy sits
between the browser and the site) instead of in this sandbox.
