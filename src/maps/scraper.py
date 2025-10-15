import asyncio
import json
from patchright.async_api import async_playwright
from config.settings import PROCESSED_POSTCODE_JSON


def load_uk_postcodes():
    with open(PROCESSED_POSTCODE_JSON, "r", encoding="utf-8") as f:
        uk_postcodes = json.loads(f.read())
        # start here: slice the list to 5 elems
        return uk_postcodes[0]


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch_persistent_context(
            user_data_dir="/temp/data",
            channel="chrome",
            headless=False,
            no_viewport=True,
        )
        page = await browser.new_page()
        await page.goto("https://www.google.com/maps")
        await asyncio.sleep(60)
        await browser.close()


if __name__ == "__main__":
    # asyncio.run(main())
    print(load_uk_postcodes())
