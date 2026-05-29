from playwright.sync_api import sync_playwright
import time



def test_example(page1: Page) -> None:
    page1.locator("#lazyKeySkills").get_by_text("editOneTheme").click()
    page1.get_by_role("textbox", name="Add skills").click()
    page1.get_by_role("textbox", name="Add skills").fill("Jen")
    page1.get_by_role("textbox", name="Add skills").click()
    page1.get_by_role("textbox", name="Add skills").fill("Jen")
    page1.get_by_text("Jenkins", exact=True).click()
    page1.get_by_role("button", name="Save").click()


with sync_playwright() as p:
    browser = p.chromium.launch_persistent_context(
        "naukri_profile",
        headless=False
    )

    page = browser.new_page()

    page.goto("https://www.naukri.com/mnjuser/profile")

    test_example(page)

    print("done")

    # Example:
    # click edit
    # add/remove space in headline
    # save

    time.sleep(5)