# Run Report - SauceDemo

## Run header

- Target: SauceDemo (https://www.saucedemo.com/)
- Date and time: 2026-11-26, approx 07:58-08:00 WIB
- Environment: one browser session, agent-driven run (Tahap 1)
- Brief: 8 flows covering locked login, normal login, price sorting,
  cart, checkout happy path, checkout validation, problem_user
  behaviour, and logout
- Accounts used: locked_out_user, standard_user, problem_user (public
  demo accounts provided by the site, no passwords recorded)
- Protocol: protocol/TEST_PROTOCOL.md
- Result summary: 8 flows run, 7 pass, 1 fail. The fail is Flow 7,
  which failed by design: it reproduced the two planted problem_user
  defects. Known-bug recall for this run: the known set was the two
  planted problem_user defects, and the agent found 2 of 2, plus 2
  extra observations that were not in the known set. The checkout on
  this site is a simulation; no payment exists and none was made.

## Flows

| # | Flow | Result | Notes |
|---|------|--------|-------|
| 1 | Locked login (locked_out_user) | Pass | Login rejected with "Epic sadface: Sorry, this user has been locked out." |
| 2 | Normal login (standard_user) | Pass | Inventory page "Products" loaded with 6 products, first is Sauce Labs Backpack at $29.99 |
| 3 | Sorting, price low to high | Pass | Order is truly ascending: $7.99, $9.99, $15.99, $15.99, $29.99, $49.99 |
| 4 | Cart | Pass | Added Onesie and Bike Light, badge showed "2", cart listed both, sum $17.98 |
| 5 | Checkout happy path | Pass | Item total $17.98, tax $1.44, total $19.42, finished with "Thank you for your order!" |
| 6 | Checkout validation, empty Postal Code | Pass | Blocked with "Error: Postal Code is required", page did not advance |
| 7 | problem_user glitches | Fail | Both planted defects reproduced: wrong product images and a sort control that does nothing (BUG-001, BUG-002) |
| 8 | Logout | Pass | Returned to the login page |

## Step log

### Flow 1 - Locked login (locked_out_user)

1. Open the login page and enter the locked_out_user demo account ->
   the login is rejected and the page shows the error "Epic sadface:
   Sorry, this user has been locked out."
2. Check that no session was started -> still on the login page, as
   expected for a locked account.

### Flow 2 - Normal login (standard_user)

1. Enter the standard_user demo account -> the inventory page loads
   with the title "Products".
2. Read the product list in the default A-Z order -> 6 products:
   Sauce Labs Backpack $29.99, Sauce Labs Bike Light $9.99, Sauce Labs
   Bolt T-Shirt $15.99, Sauce Labs Fleece Jacket $49.99, Sauce Labs
   Onesie $7.99, Test.allTheThings() T-Shirt (Red) $15.99. First
   product shown is the Sauce Labs Backpack at $29.99.

### Flow 3 - Sorting, price low to high

1. Choose "Price (low to high)" in the sort control -> the list
   reorders.
2. Read the first three products -> Sauce Labs Onesie $7.99, Sauce
   Labs Bike Light $9.99, Sauce Labs Bolt T-Shirt $15.99.
3. Read the full order -> $7.99, $9.99, $15.99, $15.99, $29.99, $49.99,
   which is ascending all the way through.

### Flow 4 - Cart

1. Add the Sauce Labs Onesie and the Sauce Labs Bike Light to the
   cart -> the cart badge shows "2".
2. Open the cart page -> both items are listed. Their prices add up to
   $17.98. The cart page itself shows no subtotal line.

### Flow 5 - Checkout happy path

1. From the cart, start checkout and submit the buyer information
   form with all fields filled -> the overview page opens.
2. Read the overview totals -> Item total $17.98, Tax $1.44, Total
   $19.42.
3. Click Finish -> the page shows "Thank you for your order!" and the
   cart is empty afterwards.

### Flow 6 - Checkout validation, empty Postal Code

1. Add one product and start checkout again.
2. Fill the name fields and leave Postal Code empty, then click
   Continue -> the page stays on the information step and shows
   "Error: Postal Code is required". The checkout does not advance.

### Flow 7 - problem_user glitches

1. Log in with the problem_user demo account -> the inventory page
   loads, but all 6 product images are the same wrong image (see
   BUG-001). Product names and prices are correct.
2. Choose "Name (Z to A)" in the sort control -> the product order
   does not change and the dropdown value stays at A-Z (see BUG-002).
3. Choose "Price (low to high)" -> same result, the order and the
   dropdown value stay at A-Z.

### Flow 8 - Logout

1. Open the menu and click Logout -> the browser returns to the login
   page.

## Findings

### BUG-001 - problem_user sees the same wrong image for every product

- Preconditions: logged in as problem_user on the inventory page.
- Steps:
  1. Log in as problem_user.
  2. Look at the product images on the inventory page.
- Expected: each product shows its own product photo.
- Actual: all 6 products show the same wrong image, a dog with a
  tennis ball. It is a 404 placeholder image (source
  /assets/sl-404-Cq1a9k9X.jpg). Product names and prices are correct,
  only the images are wrong.
- Severity: Medium

### BUG-002 - Sort control does nothing for problem_user

- Preconditions: logged in as problem_user on the inventory page.
- Steps:
  1. Log in as problem_user.
  2. Choose "Name (Z to A)" in the sort control.
  3. Choose "Price (low to high)" in the sort control.
- Expected: the product list reorders to match the chosen sort, the
  way it does for standard_user.
- Actual: nothing changes. The product order stays in the A-Z order
  and the dropdown value itself stays at A-Z after either choice.
- Severity: Medium

### OBS-001 - Cart contents persist across logout and across users

- Preconditions: one item (a Sauce Labs Backpack) left in the cart
  while logged in as standard_user, on this browser.
- Steps:
  1. Add the Backpack to the cart as standard_user.
  2. Log out.
  3. Log in as problem_user on the same browser and open the cart.
- Expected: arguably, a new user session starts with an empty cart.
- Actual: the Backpack is still in the cart for problem_user.
- Severity: Low. This is an observation, not a confirmed defect: on a
  demo site with shared demo accounts it may well be by design.

### OBS-002 - Checkout validation marks all fields with an error icon

- Preconditions: on the checkout information step with only the
  Postal Code field empty.
- Steps:
  1. Fill the first and last name fields, leave Postal Code empty.
  2. Click Continue.
- Expected: only the missing field is marked as the problem.
- Actual: the red X icon appears beside all three fields, even the
  two that are filled in. The error text itself is correct ("Error:
  Postal Code is required"), so this is a cosmetic issue only.
- Severity: Low

## Limitations

- One run, on one browser, in one session. Nothing here says how
  repeatable the results are across runs or browsers.
- No screenshots were captured in this run. The evidence for every
  result is the step log above, not images.
- The flows followed the fixed brief. This is Tahap 1: an agent
  driving a browser under a protocol, not yet an autonomous program
  that plans its own flows.
- Only the 8 briefed flows were tested. Product detail pages, the
  checkout overview's item list, and any behaviour outside the brief
  were not judged.
