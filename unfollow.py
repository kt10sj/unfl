from playwright.sync_api import sync_playwright
import time
import json


cookies = [
    {
        "name": "sessionid",
        "value": "73e95cce7a9798a01338c54fc391be08",
        "domain": ".tiktok.com",
        "path": "/"
    }
]

MAX_UNFOLLOW = 200
DELAY = 5

def run():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)
        context = browser.new_context()

        context.add_cookies(cookies)

        page = context.new_page()

        page.goto("https://www.tiktok.com/following")

        time.sleep(5)

        unfollow_count = 0

        while unfollow_count < MAX_UNFOLLOW:

            buttons = page.query_selector_all("button")

            for btn in buttons:

                try:
                    text = btn.inner_text()

                    if text == "Friends":
                        print("Bỏ qua bạn bè")
                        continue

                    if text == "Following":

                        btn.click()
                        time.sleep(1)

                        confirm = page.query_selector("button:has-text('Unfollow')")

                        if confirm:

                            confirm.click()

                            unfollow_count += 1

                            print("Đã unfollow:", unfollow_count)

                            time.sleep(DELAY)

                            if unfollow_count >= MAX_UNFOLLOW:
                                break

                except:
                    pass

            page.mouse.wheel(0, 5000)
            time.sleep(3)

        print("Hoàn thành")

        browser.close()


run()