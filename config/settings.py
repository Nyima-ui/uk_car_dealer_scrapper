from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
RAW_POSTCODE_HTML = PROJECT_ROOT / "data" / "raw" / "postcode_home.html"
PROCESSED_POSTCODE_JSON = PROJECT_ROOT / "data" / "processed" / "postcode_home.json"