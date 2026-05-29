from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch_persistent_context(
        "naukri_profile",
        headless=False
    )

    page = browser.new_page()
    page.goto("https://www.naukri.com")

    input("Login manually then press Enter...")