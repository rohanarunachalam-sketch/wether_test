from playwright.sync_api import sync_playwright
import time
import re
import csv
import io
import urllib.parse

SHEET_URL = "https://docs.google.com/spreadsheets/d/17JpRJNnuYn5RZUR2ofZVucFllfvYn7sGnS84oK3PNhM/edit?gid=0#gid=0"

# --- Extract sheet id + gid from the URL ---
match = re.search(r"/d/([a-zA-Z0-9-_]+)", SHEET_URL)
SHEET_ID = match.group(1)

gid_match = re.search(r"gid=(\d+)", SHEET_URL)
GID = gid_match.group(1) if gid_match else "0"

EXPORT_URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid={GID}"


def read_contacts_from_sheet(context):
    """
    Fetches the sheet as CSV using the browser's existing Google login
    (via context.request, which shares cookies with the page).
    This avoids Google Sheets' row-virtualization problem that a
    DOM scrape would run into on larger sheets.
    """
    print("Fetching sheet as CSV (using your logged-in Google session)...")
    response = context.request.get(EXPORT_URL)

    if response.status != 200:
        raise RuntimeError(
            f"Could not export sheet as CSV (status {response.status}). "
            f"Make sure the Google account logged into this Chrome profile "
            f"has at least view access to the sheet."
        )

    csv_text = response.text()
    reader = csv.reader(io.StringIO(csv_text))
    rows = list(reader)

    if not rows:
        return []

    contacts = []
    # Skip header row
    for row in rows[1:]:
        if len(row) < 3:
            continue

        name = row[0].strip()
        phone = row[1].strip()
        message = row[2].strip()

        if not phone or not message:
            continue

        phone = phone.replace(" ", "").replace("-", "")
        if not phone.startswith("+"):
            phone = "+" + phone

        contacts.append({"name": name, "phone": phone, "message": message})

    return contacts


def wait_for_message_box_filled(page, expected_text, timeout_ms=15000):
    """
    Waits until the message box actually contains text (not just exists),
    so we don't click Send on an empty box.
    """
    box = page.locator('div[contenteditable="true"][role="textbox"]').last
    box.wait_for(timeout=timeout_ms)

    deadline = time.time() + (timeout_ms / 1000)
    while time.time() < deadline:
        content = box.inner_text().strip()
        if content:
            return box
        page.wait_for_timeout(300)

    # Return the box anyway; caller decides what to do if it's still empty
    return box


def send_current_message(page, box):
    """
    Tries the Send button first; falls back to pressing Enter
    in the message box if the button isn't found.
    """
    send_button = page.locator('button[aria-label="Send"]')
    try:
        send_button.wait_for(timeout=5000)
        send_button.click()
        return True
    except Exception:
        try:
            box.click()
            box.press("Enter")
            return True
        except Exception:
            return False


def main():
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        context = browser.contexts[0]

        # =========================================
        # READ GOOGLE SHEET (via CSV export, not DOM scrape)
        # =========================================
        contacts = read_contacts_from_sheet(context)

        print(f"\nFound {len(contacts)} contact(s) in the sheet:")
        for c in contacts:
            print(c)

        if not contacts:
            print("No contacts to message. Exiting.")
            return

        # =========================================
        # OPEN WHATSAPP
        # =========================================
        whatsapp = context.new_page()
        print("\nOpening WhatsApp Web...")
        whatsapp.goto("https://web.whatsapp.com", wait_until="domcontentloaded")

        print("Waiting for WhatsApp Web...")
        try:
            whatsapp.locator(
                'div[contenteditable="true"][role="textbox"]'
            ).first.wait_for(timeout=60000)
            print("WhatsApp is already logged in.")
        except Exception:
            print("\nQR code may be displayed. Scan it with your phone.")
            whatsapp.locator(
                'div[contenteditable="true"][role="textbox"]'
            ).first.wait_for(timeout=120000)
            print("WhatsApp login successful.")

        # =========================================
        # SEND MESSAGES
        # =========================================
        sent, failed = [], []

        for contact in contacts:
            name = contact["name"]
            phone = contact["phone"]
            message = contact["message"]

            print("\n-----------------------------")
            print("Sending to:", name, phone)

            encoded_message = urllib.parse.quote(message)
            chat_url = (
                f"https://web.whatsapp.com/send"
                f"?phone={phone.replace('+', '')}"
                f"&text={encoded_message}"
            )

            try:
                whatsapp.goto(chat_url, wait_until="domcontentloaded")
                whatsapp.wait_for_timeout(4000)

                box = wait_for_message_box_filled(whatsapp, message)

                ok = send_current_message(whatsapp, box)
                if ok:
                    print("Message sent.")
                    sent.append(contact)
                else:
                    print("Could not find Send button or send via Enter.")
                    failed.append(contact)

                # Pace the sends to reduce risk of WhatsApp rate-limiting/flagging the number
                time.sleep(5)

            except Exception as e:
                print("Could not send message. Error:", e)
                failed.append(contact)

        print("\n================================")
        print(f"Finished. Sent: {len(sent)}  Failed: {len(failed)}")
        if failed:
            print("Failed contacts:")
            for c in failed:
                print(" -", c["name"], c["phone"])
        print("================================")

        input("Press ENTER to close...")


if __name__ == "__main__":
    main()