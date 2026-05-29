from playwright.sync_api import sync_playwright
import time

from pathlib import Path
from datetime import datetime
import shutil

RESUME_FILE = "Resume\\Pushkraj Kulkarni.pdf"


def create_updated_resume():
    original_file = Path(RESUME_FILE)

    today = datetime.now().strftime("%Y-%m-%d")

    new_file_name = f"{original_file.stem}_{today}{original_file.suffix}"

    new_file_path = original_file.parent / new_file_name

    shutil.copy(original_file, new_file_path)

    return str(new_file_path)


def update_resume(page1):

    updated_resume_path = create_updated_resume()

    try:
            page1.locator("#attachCV").set_input_files(
                updated_resume_path
            )

            print(f"Uploaded: {updated_resume_path}")

            locator = page.locator("#attachCV")

            locator.highlight()
            time.sleep(5)

    except Exception as e:
        print(f"An error occurred: {e}")

with sync_playwright() as p:
    browser = p.chromium.launch_persistent_context(
        "naukri_profile",
        headless=False
    )

    page = browser.new_page()

    page.goto("https://www.naukri.com/mnjuser/profile")
    update_resume(page)
    # page.pause()
    print("Program completed")

    # Example:
    # click edit
    # add/remove space in headline
    # save

