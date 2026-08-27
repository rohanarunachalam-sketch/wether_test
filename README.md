# Weather Data Automation using PyAutoGUI

## Project Overview

This project uses Python and PyAutoGUI to automate the process of collecting weather information from Google and entering the result into a Google Sheet.

## Automation Process

1. Open Google Chrome using PyAutoGUI.
2. Open Google and search for the weather in Chennai.
3. Copy the weather page content.
4. Extract the temperature using Regular Expressions (Regex).
5. Open the Google Sheet.
6. Enter the current date and time.
7. Enter the extracted temperature.
8. Enter a comment about the weather.

## Technologies Used

- Python
- PyAutoGUI
- Pyperclip
- Regular Expressions (re)
- DateTime
- Google Chrome
- Google Search
- Google Sheets

## Python Libraries

Install the required libraries:

```bash
pip install pyautogui pyperclip
