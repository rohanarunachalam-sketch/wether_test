# Weather Report Automation using PyAutoGUI

This project is a simple Python automation program that uses PyAutoGUI to get the current weather temperature from Google and enter the result into a Google Sheet.

## Project Description

The program performs the following steps:

1. Opens Google Chrome.
2. Opens Google.
3. Searches for the weather in Chennai.
4. Copies the weather page data.
5. Uses a regular expression to find the temperature in °C.
6. Opens a new browser tab.
7. Opens a Google Sheet.
8. Enters the date and time.
9. Enters the current temperature.
10. Adds a short weather comment.

## Technologies Used

- Python
- PyAutoGUI
- Pyperclip
- Regular Expressions (`re`)
- Google Chrome
- Google Search
- Google Sheets

## Python Libraries

The project uses the following Python libraries:

```text
pyautogui
pyperclip
re
datetime