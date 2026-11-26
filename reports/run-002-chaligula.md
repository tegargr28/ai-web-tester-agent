# Run Report - Chaligula

## Run header

- Target: Chaligula (https://chaligula.netlify.app/), API at
  chaligula-api.vercel.app
- Date and time: 2026-11-26, approx 09:40-09:46 WIB
- Environment: one browser session, agent-driven run (Tahap 1). The
  browser arrived already logged in as the demo customer
  user@chaligula.com; this matters for OBS-001 below.
- Brief: 9 flows covering the homepage and catalogue, category
  filtering, registration, a wrong-password login, a normal login, a
  product detail page, quantity behaviour through the UI, a normal
  checkout, and logout with a direct-access check. The store is in
  test mode; checkouts stopped at the Xendit Test Mode page and no
  payment was completed.
- Accounts used: a new test account created during this run (Agent
  Tester, agent.tester.002@example.com, no password recorded), plus
  the demo customer session the browser arrived with
- Protocol: protocol/TEST_PROTOCOL.md
- Result summary: 9 flows run: 7 pass (one of them on retry), 1 fail,
  and 1 pass with findings. The agent was deliberately not told the
  known bugs from my earlier Chaligula QA work, so this run doubles
  as a recall test. Known-bug recall: 1 of 2 known bugs re-found
  through the UI. The other known bug is API-only and could not be
  reached from the UI in this run. See the recall scoring section
  below.

## Flows

| # | Flow | Result | Notes |
|---|------|--------|-------|
| 1 | Homepage and catalogue | Pass | 8 products listed with names and prices; the images are wrong (BUG-001) |
| 2 | Categories | Pass | Outerwear filter reduced the list from 8 to 2 correctly; heading still says "Shop All" (BUG-008) |
| 3 | Register a new account | Pass | Account created, welcomed by name, profile shows the registered details |
| 4 | Login with a wrong password | Pass | Rejected with "Invalid credentials" |
| 5 | Login | Pass | "Welcome back, Agent Tester", dashboard shows the new account |
| 6 | Product detail page | Fail | Page is complete and size validation works, but no stock information is shown anywhere although stock is enforced elsewhere (BUG-002); first render was empty for several seconds (BUG-006) |
| 7 | Quantity abuse through the UI | Pass with findings | Quantity cannot be typed; the + button stopped silently at 15, which was the stock level (BUG-003). Checkout with 15 succeeded and stopped at Xendit Test Mode |
| 8 | Normal checkout | Pass (on retry) | First attempt correctly refused at payment because Flow 7 had used up the stock; retry with a different product reached Xendit Test Mode |
| 9 | Logout and direct access | Pass | Opening /dashboard while logged out redirected to the login page, no account data shown |

## Step log

### Flow 1 - Homepage and catalogue

1. Open https://chaligula.netlify.app/ -> the shop loads with 8
   products, each with a name and a price: Nocturne Wool Coat
   Rp1.850.000 (marked SALE), Obsidian Leather Jacket Rp2.400.000,
   Midnight Silk Shirt Rp720.000, Raven Oversized Tee Rp320.000
   (marked SALE), Eclipse Tailored Trousers Rp890.000, Shadow Cargo
   Pants Rp650.000, Gilded Chain Necklace Rp480.000, Crimson Signet
   Ring Rp390.000.
2. Look at the product images -> 7 of the 8 products show the same
   pink dahlia photo (in two crops), and the Crimson Signet Ring
   shows an unrelated purple network diagram. The 3 Featured
   Collections cards all use the same dahlia photo as well. See
   BUG-001.

### Flow 2 - Categories

1. Open the Outerwear category -> the product list goes from 8
   products down to 2 pieces, which matches the two outerwear
   products in the catalogue.
2. Read the page heading -> it still says "Shop All" even though a
   category filter is active. See BUG-008.

### Flow 3 - Register a new account

1. Fill the registration form with the name Agent Tester and the
   email agent.tester.002@example.com, and submit -> the account is
   created and the site welcomes the new user by name.
2. Open the profile -> it shows the name and email that were just
   registered.

### Flow 4 - Login with a wrong password

1. Log out, then try to log in with the new account's email and a
   deliberately wrong password -> the login is rejected with the
   exact text "Invalid credentials".

### Flow 5 - Login

1. Log in with the correct password -> the site shows "Welcome back,
   Agent Tester" and the dashboard belongs to the new account.

### Flow 6 - Product detail page

1. Open the Raven Oversized Tee product page -> the first render
   shows only the page footer for several seconds before the content
   appears. See BUG-006.
2. Read the loaded page -> sizes and colours are offered, and trying
   to add the product without choosing a size triggers the "Select a
   size" validation, which works.
3. Look for stock information -> there is none anywhere on the page,
   even though stock is enforced later in the cart and at payment.
   See BUG-002.

### Flow 7 - Quantity abuse through the UI

1. On the Raven Oversized Tee (size M, Onyx), try to type a quantity
   directly -> the quantity field is not typeable; the quantity can
   only be changed with the + and - buttons.
2. Keep pressing + -> the quantity rises from 1 to 15 and then stops.
   Nothing says why it stopped and the button still looks enabled.
   15 turned out to be the stock level of that variant. See BUG-003.
3. Check out with the quantity of 15 -> the checkout succeeds and
   creates the order CHG-MWWY8NML-0160 with a total of Rp4.825.000.
   The order is labelled "1 item(s)" even though it holds 15 pieces.
   See BUG-004.
4. Continue to payment -> the Xendit Test Mode page opens. The run
   stops here; no payment is made.

### Flow 8 - Normal checkout

1. Try a normal checkout of one Raven Oversized Tee -> at the
   payment step the site refuses with the toast "Insufficient stock
   for Raven Oversized Tee (M/Onyx). Only 0 left." This refusal is
   correct behaviour: Flow 7's order had used up all 15 pieces of
   that variant.
2. Retry with one Midnight Silk Shirt instead -> the checkout goes
   through, creates the order CHG-MWWYB0G3-4069 with a total of
   Rp745.000, and reaches the Xendit Test Mode page. The run stops
   here; no payment is made.
3. Open the dashboard -> both orders from this session are listed as
   PENDING.
4. Note on the checkout form, in both attempts and in Flow 7: the
   shipping address fields come up blank every time and are never
   saved; only the recipient name is pre-filled. See BUG-005.

### Flow 9 - Logout and direct access

1. Log out, then open /dashboard directly -> the browser is
   redirected to the login page (with a redirect parameter in the
   address). No account data is shown.

## Findings

### BUG-001 - All products share placeholder or wrong images

- Preconditions: on the homepage or any catalogue listing.
- Steps:
  1. Open the homepage.
  2. Look at the product images, the Featured Collections cards, and
     a product detail gallery.
- Expected: each product shows its own product photo.
- Actual: 7 of the 8 products show the same pink dahlia photo (in
  two different crops). The eighth, the Crimson Signet Ring, shows
  an unrelated purple network diagram. All 3 Featured Collections
  cards use the same dahlia photo, and the thumbnails in the product
  detail gallery duplicate the same image.
- Severity: Medium

### BUG-002 - No stock information on product pages, although stock is enforced

- Preconditions: on any product detail page.
- Steps:
  1. Open the Raven Oversized Tee product page.
  2. Look for the available stock, then compare with the cart (which
     caps the quantity at the stock level) and with a checkout at 0
     stock (which is refused at payment).
- Expected: the product page shows how many pieces are available, or
  at least whether the product is in stock, since the shop enforces
  stock limits later.
- Actual: no stock information appears anywhere on the product page.
  A buyer only learns the limit by hitting it in the cart, or learns
  the product is gone at the payment step.
- Severity: Medium

### BUG-003 - Quantity + button stops silently at the stock limit

- Preconditions: on a product page or in the cart, with a variant
  that has limited stock (15 pieces in this run).
- Steps:
  1. Try to type a quantity directly.
  2. Press the + button repeatedly past the stock level.
- Expected: typing a quantity works, or the + button disables
  itself at the limit with a message such as "only 15 available".
- Actual: the quantity cannot be typed at all, so extreme values
  cannot be entered through the UI. The + button raises the
  quantity to 15 and then silently stops; no message appears and
  the button still looks enabled.
- Severity: Low

### OBS-001 - Order history looks unreliable, possibly not scoped per account

- Preconditions: the browser arrived already logged in as the demo
  customer user@chaligula.com, whose dashboard showed 4 orders from
  25 November. This observation needs verification before it can be
  called a defect.
- Steps:
  1. Note the 4 orders on the demo customer's dashboard.
  2. Register the brand-new account agent.tester.002@example.com
     and open its dashboard before it has ordered anything.
  3. Place this session's 2 orders and open the dashboard again.
- Expected: a brand-new account's order history is empty, and each
  account only ever sees its own orders.
- Actual: right after registering, the new account's dashboard
  showed the same 4 orders the demo customer had, before the new
  account had ordered anything. After this session's 2 orders, the
  dashboard showed only those 2 and the 4 older orders had
  disappeared.
- Severity: not rated. This is an observation flagged as important,
  not a confirmed defect. A carried-over browser session from
  before the run may explain part of what was seen, so it needs a
  clean-session retest before anyone treats it as a bug.

### BUG-004 - Order item count counts lines, not quantity

- Preconditions: an order containing one product line with a
  quantity above 1 (order CHG-MWWY8NML-0160, quantity 15).
- Steps:
  1. Place an order for 15 pieces of one product variant.
  2. Read the item count shown for the order.
- Expected: the order shows 15 items.
- Actual: the order is labelled "1 item(s)". The count is the number
  of product lines, not the total quantity, which misleads anyone
  skimming their order history.
- Severity: Low

### BUG-005 - Shipping address is never saved between checkouts

- Preconditions: logged in, checking out more than once (3 checkout
  attempts in this run).
- Steps:
  1. Complete the shipping address fields during a checkout.
  2. Start another checkout and look at the address fields.
- Expected: the address from the earlier checkout is saved to the
  account and offered pre-filled.
- Actual: the address fields are blank on every checkout. Only the
  recipient name is pre-filled.
- Severity: Low

### BUG-006 - Pages render empty for several seconds, and the header flickers

- Preconditions: opening product or dashboard pages.
- Steps:
  1. Open a product detail page or the dashboard.
  2. Watch the first seconds of the load, and the header while
     signed in.
- Expected: the page content appears promptly, and the header shows
  the signed-in state right away.
- Actual: pages render footer-only for several seconds before the
  content appears. While signed in, the header briefly shows LOGIN
  before switching to the account state.
- Severity: Low

### BUG-007 - Reviews section is in Indonesian, the rest of the site is in English

- Preconditions: on any product detail page.
- Steps:
  1. Open a product page and scroll to the Reviews section.
- Expected: one language across the site, which is English
  everywhere else.
- Actual: the Reviews section is in Indonesian, with headings and
  buttons such as "BERI PENILAIANMU" and "KIRIM ULASAN", while the
  rest of the page and site is in English.
- Severity: Low

### BUG-008 - Filtered shop page still says "Shop All"

- Preconditions: on the shop page with a category filter active.
- Steps:
  1. Open the Outerwear category.
  2. Read the page heading.
- Expected: the heading names the active category.
- Actual: the heading stays "Shop All" even though only the
  category's products are listed.
- Severity: Low

## Recall scoring

This run doubles as a recall test against the two bugs I already
knew from my own Chaligula QA work. The agent was not told about
either of them before the run.

- Known bug BUG-002 from the Chaligula QA project (all products and
  categories show the same placeholder image): FOUND. The agent
  found it on its own and with more detail than the original report:
  it also caught that the Crimson Signet Ring shows an unrelated
  network diagram image, and that the Featured Collections cards and
  detail gallery thumbnails reuse the same photo. It is BUG-001 in
  this report. Recall hit.
- Known bug BUG-001 from the Chaligula QA project (ordering a
  quantity far above stock returns HTTP 500 instead of a 400
  validation error): NOT reproduced in this run. The run shows why.
  That bug was originally found through the API. Through the UI, the
  quantity cannot be typed and the + control silently caps at the
  stock level, so an over-stock request can never be sent from the
  UI at all. The agent found that silent-cap behaviour instead
  (BUG-003 in this report).
- Score for this run: 1 of 2 known bugs re-found through the UI. The
  other is API-only and out of reach of a UI-only run. A future run
  needs an API probe to cover BUG-001.

## Side effects

This run changed real data on the live test-mode store, and I am
recording it here so nothing comes as a surprise later:

- A test account now exists on the live store: Agent Tester,
  agent.tester.002@example.com, created during Flow 3.
- Two unpaid orders now exist, both PENDING and both abandoned at
  the Xendit Test Mode page: CHG-MWWY8NML-0160 for Rp4.825.000
  (Flow 7) and CHG-MWWYB0G3-4069 for Rp745.000 (Flow 8). No payment
  was completed and no money moved.
- The Raven Oversized Tee, size M, Onyx variant had its stock
  consumed from 15 to 0 by the Flow 7 order. Until that pending
  order expires or is cancelled, the variant behaves as out of
  stock at payment, which is exactly what Flow 8's first attempt
  ran into.

## Limitations

- One run, on one browser, in one session. Nothing here says how
  repeatable the results are across runs or browsers.
- No screenshots were captured in this run. The evidence for every
  result is the step log above, not images.
- This run was UI only. No API probing was done, which is why the
  known API bug (Chaligula QA BUG-001, the over-stock HTTP 500)
  could not be covered. See the recall scoring section.
- The browser arrived with a pre-existing logged-in session as the
  demo customer. That carried-over session may have influenced
  OBS-001, which is why that finding is marked as an observation
  needing a clean-session retest rather than a confirmed defect.
- The flows followed the fixed brief. This is Tahap 1: an agent
  driving a browser under a protocol, not yet an autonomous program
  that plans its own flows.
- Checkouts were stopped at the Xendit Test Mode page on purpose.
  Payment completion, payment callbacks, and everything after them
  were not tested.
