# Test Protocol

Every agent run follows this protocol, in this order. The point of a
fixed protocol is that two runs on the same site can be compared, and a
reader can trust that a "pass" means the steps were actually done.

## Before the run

Record in the run report header:

- Target site name and URL.
- Date and time of the run.
- Environment: browser used, and anything unusual about the session.
- The flows to be tested, taken from the test brief.
- The accounts to be used (demo or test accounts only, no passwords
  written in the report).
- Any flows from the brief that are known in advance to be out of
  scope, with the reason.

## During the run

- One flow at a time. Finish or block a flow before starting the next.
- Log every action as it is taken: what was clicked, typed, or
  submitted, and what the page showed in response (text, error
  messages, redirects, status codes where visible).
- Try the invalid version of important inputs, not only the happy path:
  wrong credentials, empty required fields, values out of range.
- Never invent a result. If the page does not show something, the log
  says it was not shown.
- If a page cannot be reached, an element cannot be found, or the
  session breaks, mark the step BLOCKED with the reason and move on.
  A blocked step is never counted as a pass.
- Stop before any real payment step. Test mode or stopping at the
  payment form is enough.
- When something looks wrong, note it as a finding on the spot, with
  the exact steps that led to it, while the steps are still fresh.

## After the run

- Summary table: one row per flow, result pass, fail, or blocked.
- Findings list: one bug report per problem, in the standard format
  (title, preconditions, steps, expected, actual, severity).
- Counts in the summary must match the log. If three flows failed, the
  table shows three fails.
- Honest limitations section: what was not tested, what was blocked,
  and anything the agent could not judge (for example visual layout
  quality or business rules it does not know).

## Standard starter flow set

For a typical site with login and a main task (a web shop, a banking
demo, a small business app), start with these flows and adapt the main
happy path to the site:

1. **Login, valid.** Log in with the demo account. Expected: the main
   page loads and shows the logged-in state.
2. **Login, invalid.** Wrong password. Expected: a clear error message,
   no login, no crash or blank page.
3. **Login, locked or restricted account** (if the site provides one).
   Expected: the site explains the account cannot be used.
4. **Main happy path.** The site's core task end to end. For a shop:
   browse products, open one, add to cart, go to checkout, fill the
   form, stop before real payment. For a banking demo: view accounts,
   open one account's details, return.
5. **Form validation.** Submit the main form with empty required
   fields, then with one clearly invalid value. Expected: specific
   validation messages, nothing is saved or submitted.
6. **Quantity or limit abuse** (where the site has quantities, amounts,
   or limits). Try a value far above the allowed maximum. Expected: a
   validation error, not a server error.
7. **Sort and filter sanity.** Change the sort order or apply a filter.
   Expected: the list actually changes in the way the control promises.
8. **Logout.** Log out and try to open an inside page directly.
   Expected: the site asks for login again instead of showing the page.
