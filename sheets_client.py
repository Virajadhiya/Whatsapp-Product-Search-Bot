import gspread
from google.oauth2.service_account import Credentials

SCOPES = ["https://www.googleapis.com/auth/spreadsheets.readonly"]
CREDS_FILE = "service-account.json"  # JSON key file in same folder

# 👉 Replace this with your actual sheet ID
SPREADSHEET_ID = "1l7nxOzxiM_dBGSf60kteqAhilEe5LQYbdu33d30INGM"


def get_sheet():
    """Return the first worksheet object from the spreadsheet."""
    creds = Credentials.from_service_account_file(CREDS_FILE, scopes=SCOPES)
    client = gspread.authorize(creds)
    return client.open_by_key(SPREADSHEET_ID).sheet1  # first sheet


def get_all_products():
    """
    Fetch all rows as a list of dicts.
    Only return products where 'available' is 'yes'.
    """
    sheet = get_sheet()
    rows = sheet.get_all_records()  # list[dict]

    products = [
        r for r in rows
        if str(r.get("available", "")).strip().lower() == "yes"
    ]
    return products


if __name__ == "__main__":
    # Quick test: run "python sheets_client.py"
    products = get_all_products()
    print(products)
