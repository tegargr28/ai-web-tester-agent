"""Tahap 2 proof: can a local scripted browser run inside this sandbox?

Opens SauceDemo, logs in with the public demo account, counts the
products on the inventory page, and saves a screenshot as evidence.
"""
import os

from playwright.sync_api import sync_playwright

URL = "https://www.saucedemo.com/"
USER = "standard_user"
# SauceDemo's demo password is printed openly on its own login page.
# It is read from the environment so no credential sits in the code:
# set SAUCEDEMO_PASSWORD to the password shown on that page.
PASSWORD = os.environ.get("SAUCEDEMO_PASSWORD", "")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto(URL, timeout=60000)
    page.fill("#user-name", USER)
    page.fill("#password", PASSWORD)
    page.click("#login-button")
    page.wait_for_selector(".inventory_item", timeout=30000)
    print("URL after login:", page.url)
    print("Page title:", page.title())
    items = page.query_selector_all(".inventory_item")
    print("Products found:", len(items))
    names = [el.inner_text() for el in page.query_selector_all(".inventory_item_name")]
    for n in names:
        print(" -", n)
    page.screenshot(path="proof-inventory.png", full_page=True)
    print("Screenshot saved: proof-inventory.png")
    browser.close()
print("PROOF OK")
