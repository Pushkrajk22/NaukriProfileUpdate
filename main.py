from playwright.sync_api import sync_playwright
import time

from pathlib import Path
from datetime import datetime
import shutil

from telegram_notifer import send_telegram_message

RESUME_FILE = "Resume\\Pushkraj Kulkarni.pdf"

telegram_logs = []

import sys

log_file = open("./Logs/NaukriAutomation.log", "a", encoding="utf-8")

sys.stdout = log_file


# Your application
# Functions imported from functions.py will also write here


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
            telegram_logs.append(f"Uploaded: {updated_resume_path}")

            # locator = page1.locator("#attachCV")

            # locator.highlight()

            # Wait for Naukri's successful upload confirmation
            success_message = page1.get_by_text(
                "Resume has been successfully uploaded.",
                exact=True
            )

            success_message.wait_for(state="visible", timeout=30000)

            print("Resume upload confirmed successfully.")
            telegram_logs.append("Resume upload confirmed successfully.")

            # Give the browser a moment to release the file handle
            time.sleep(2)

    except Exception as e:
        print(f"An error occurred: {e}")
        print("Url is",page1.url)
        print("Page title is", page1.title())
        page1.screenshot(path="debug.png", full_page=True)
        telegram_logs.append(f"Error: {e}")
    finally:
        # Clean up the updated resume file
        Path(updated_resume_path).unlink(missing_ok=True)


with sync_playwright() as p:
    print(f"============Running at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}=============\n")
    browser = p.chromium.launch_persistent_context(
        "naukri_profile",
        headless=False,
        args=[
        "--disable-blink-features=AutomationControlled"
    ]
    )
    page = browser.new_page()

    try:
        page.goto("https://www.naukri.com/mnjuser/profile")

        # wait for the page to load
        time.sleep(5)

        update_resume(page)
        # page.pause()
        print("Program completed")

    except Exception as e:
        print(f"An error occurred: {e}")
        telegram_logs.append(f"Error: {e}")

    # Send Telegram notifications
    for log in telegram_logs:
        send_telegram_message(log)


print(f"{"="*50}=\n")