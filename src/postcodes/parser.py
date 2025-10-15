from pathlib import Path
import sys

root_dir = Path(__file__).parent.parent.parent
sys.path.insert(0, str(root_dir))

from bs4 import BeautifulSoup
import json
from config.settings import RAW_POSTCODE_HTML, PROCESSED_POSTCODE_JSON


def load_html():
    try:
        with open(RAW_POSTCODE_HTML, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: {RAW_POSTCODE_HTML} not found")
        return None


def save_parsed_data(data):
    with open(PROCESSED_POSTCODE_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def parse_html():
    try:
        html_content = load_html()
        if not html_content:
            return

        soup = BeautifulSoup(html_content, "html.parser")
        postcode_table = soup.find("tbody")

        table_rows = postcode_table.find_all("tr")
        uk_postcodes = []
        for row in table_rows:
            postcode_links = row.select("td a")
            if not postcode_links:
                continue

            postcode = postcode_links[0].text.strip()
            if postcode:
                uk_postcodes.append(postcode)

        return uk_postcodes
    except Exception as e:
        print(f"Error while parsing postcode html as {e}")


if __name__ == "__main__":
    parse_html()
