# WhatsApp Automation Using Playwright

## 📌 Project Overview

This project automates WhatsApp messaging using **Playwright and Python**.

The contact details are stored in a **Google Sheet** containing:

* Name
* Phone Number
* Message

The program reads the contact information from the Google Sheet and uses **WhatsApp Web** to send the corresponding message to each phone number.

---

## 🔄 Automation Workflow

```text
Google Sheet
     ↓
Read Name / Phone / Message
     ↓
Connect to Chrome using Playwright
     ↓
Open WhatsApp Web
     ↓
Check WhatsApp Login
     ↓
Scan QR Code if required
     ↓
Open WhatsApp Chat
     ↓
Type Message
     ↓
Send Message
     ↓
Move to Next Contact
```

---

## 🛠️ Technologies Used

* Python
* Playwright
* Google Sheets
* Google Chrome
* WhatsApp Web

---

## 📂 Google Sheet Format

The Google Sheet should contain three columns:

| Name  | Phone         | Message            |
| ----- | ------------- | ------------------ |
| Rohan | +919498825025 | Hello Rohan        |
| Arun  | +919876543210 | Hi Arun            |
| Kumar | +919876543211 | Good morning Kumar |

The first row is treated as the header.

---

## ⚙️ How It Works

### 1. Connect to Existing Chrome

The program connects to a Chrome instance running with remote debugging enabled.

```python
browser = p.chromium.connect_over_cdp(
    "http://127.0.0.1:9222"
)
```

This allows Playwright to control the existing Chrome session.

### 2. Read Google Sheet

The program extracts the Google Sheet ID and GID from the provided URL.

It then creates a CSV export URL:

```text
https://docs.google.com/spreadsheets/d/SHEET_ID/export?format=csv&gid=GID
```

The CSV is requested through Playwright's browser context so the existing Google login session can be used.

### 3. Process Contact Information

For each row, the program extracts:

```text
Name
Phone
Message
```

Phone numbers are cleaned by removing spaces and hyphens.

If the number does not contain `+`, the program adds it automatically.

### 4. Open WhatsApp Web

Playwright opens:

```text
https://web.whatsapp.com
```

The program waits for WhatsApp Web to become ready.

If a QR code appears, the user can scan it using their phone.

### 5. Open the WhatsApp Chat

The program creates a WhatsApp chat URL using the phone number:

```text
https://web.whatsapp.com/send?phone=PHONE_NUMBER
```

It then waits for the chat to load.

### 6. Send the Message

The message is entered into the WhatsApp message box.

The program first tries to find and click the **Send** button.

If the Send button cannot be found, it falls back to pressing **Enter**.

### 7. Process All Contacts

The program continues through every contact in the Google Sheet.

At the end, it displays:

```text
Finished. Sent: X  Failed: Y
```

---

## 📦 Installation

Create and activate a Python virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install Playwright:

```bash
pip install playwright
```

Install the required Playwright browser:

```bash
playwright install
```

---

## 🚀 Running the Project

### Step 1: Start Chrome with Remote Debugging

Close Chrome first.

Then run:

```cmd
"C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="%TEMP%\chrome-playwright"
```

### Step 2: Verify Chrome Debugging

Open another CMD window:

```cmd
curl http://127.0.0.1:9222/json/version
```

If Chrome is running correctly, the response should contain:

```text
"Browser": "Chrome/..."
```

and:

```text
"webSocketDebuggerUrl"
```

### Step 3: Run the Python Program

Activate the virtual environment:

```cmd
venv\Scripts\activate
```

Then run:

```cmd
python open_existing_chrome.py
```

---

## 🔐 Google Sheet Access

The Google account used by the Chrome profile must have permission to view the Google Sheet.

If the sheet is private, make sure the logged-in Google account has access.

---

## 📱 Phone Number Format

For international WhatsApp numbers, use the country code.

For India:

```text
+919498825025
```

The program removes spaces and hyphens before creating the WhatsApp chat URL.

Example:

```text
+91 94988 25025
```

becomes:

```text
+919498825025
```

---

## ⚠️ Important Notes

* Keep Chrome running with remote debugging enabled while the Python program is running.
* WhatsApp Web must be logged in before messages can be sent.
* Test the automation with a small number of contacts first.
* Use the automation only for people you have permission to contact.
* Avoid sending large numbers of messages rapidly, as WhatsApp may apply anti-spam or rate-limiting measures.
* Do not use the automation for spam or unsolicited bulk messaging.

---

## 📊 Error Handling

The program maintains two lists:

```python
sent = []
failed = []
```

Successfully sent messages are added to `sent`.

Messages that could not be sent are added to `failed`.

At the end, the program displays the total number of successful and failed messages.

---

## 🎯 Project Objective

The objective of this project is to learn how **browser automation with Playwright** can be combined with **Google Sheets as a data source** to automate repetitive communication tasks through a web application.

---

## 👨‍💻 Author

**Rohan Arunachalam**

Python | Playwright | Browser Automation
