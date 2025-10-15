from pathlib import Path
import sys

root_dir = Path(__file__).parent.parent.parent
sys.path.insert(0, str(root_dir))

import time
import random
import requests
from bs4 import BeautifulSoup
from config.settings import RAW_POSTCODE_HTML
from parser import parse_html, save_parsed_data


def fetch_area_postcodes():
    try:
        response = requests.get("https://www.doogal.co.uk/UKPostcodes")
        print(response.status_code)
        with open(RAW_POSTCODE_HTML, "w", encoding="utf-8") as f:
            f.write(response.text)
    except Exception as e:
        print(f"Error fetching UK postcodes {e}")


def fetch_district_postcodes(area_postcodes):
    if not area_postcodes:
        return []
    uk_postcodes = []
    for i, postcode in enumerate(area_postcodes):
        try:
            url = f"https://www.doogal.co.uk/UKPostcodes?Search={postcode}"
            response = requests.get(
                url,
                timeout=30,
                headers={
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36"
                },
            )

            print(
                f"[{i + 1}/{len(area_postcodes)}] {postcode} : {response.status_code}"
            )
            soup = BeautifulSoup(response.text, "html.parser")
            h4_tag = soup.find("h4", string="Filter by district")
            if not h4_tag:
                print(f"⚠️ No districts found for {postcode}")
                uk_postcodes.append({postcode: []})
                time.sleep(random.uniform(4, 8))
                continue

            district_codes_elem = h4_tag.find_next_siblings("a")
            district_codes = [code.text.strip() for code in district_codes_elem]

            uk_postcodes.append({postcode: district_codes})
            print(f"✅ Found {len(district_codes)} district codes")
            time.sleep(random.uniform(5, 9))

        except requests.exceptions.Timeout:
            print(f"❌ Timeout for {postcode}, skipping....")
            uk_postcodes.append({postcode: []})
            time.sleep(5)

        except requests.exceptions.RequestException as e:
            print(f"❌ Request error for {postcode} : {e}")
            uk_postcodes.append({postcode: []})
            time.sleep(5)

        except Exception as e:
            print(f"❌ Unexpected error for {postcode} : {e}")
            uk_postcodes.append({postcode: []})

    return uk_postcodes


def main():
    fetch_area_postcodes()
    uk_area_postcodes = parse_html()
    uk_postcodes = fetch_district_postcodes(uk_area_postcodes)
    save_parsed_data(uk_postcodes)


if __name__ == "__main__":
    main()
