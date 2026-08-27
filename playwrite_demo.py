import pyautogui
import time
import pyperclip
import re
from datetime import datetime

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5


print("Step 1: Open the Chrome browser...")

pyautogui.press('win')
time.sleep(1)

pyautogui.write('chrome', interval=0.15)
time.sleep(1)

pyautogui.press('enter')
time.sleep(5)


print("Step 2: Get the weather data from Google...")

pyautogui.hotkey('ctrl', 'l')
time.sleep(1)

pyautogui.write(
    'https://www.google.com/search?q=weather+in+Chennai',
    interval=0.15
)

pyautogui.press('enter')
time.sleep(6)


print("Step 3: Copy the weather page...")

pyautogui.hotkey('ctrl', 'a')
time.sleep(1)

pyautogui.hotkey('ctrl', 'c')
time.sleep(2)

weather_page = pyperclip.paste()


print("Step 4: Find the temperature...")

temperature = re.search(
    r'\b\d{1,2}\s*°?C\b',
    weather_page
)

if temperature:
    weather_data = temperature.group()
    print("Temperature:", weather_data)
else:
    weather_data = "Weather not found"
    print("Temperature not found")


print("Step 5: Open a new tab...")

pyautogui.hotkey('ctrl', 't')
time.sleep(1)


print("Step 6: Open Google Sheet...")

pyautogui.write(
    'https://docs.google.com/spreadsheets/d/17JpRJNnuYn5RZUR2ofZVucFllfvYn7sGnS84oK3PNhM/edit?gid=0#gid=0',
    interval=0.05
)

pyautogui.press('enter')
time.sleep(8)


print("Step 7: Enter the report...")

# Click the first cell
pyautogui.click(97, 379)
time.sleep(1)


# Get today's date and time
current_time = datetime.now().strftime(
    "%Y-%m-%d %H:%M:%S"
)


# Enter date and time
pyautogui.write(current_time)

pyautogui.press('tab')


# Enter weather
pyautogui.write(weather_data)

pyautogui.press('tab')


# Enter comment
pyautogui.write(
    "Good for outdoor activities"
)

time.sleep(5)


print("Done!")
print("Date and Time:", current_time)
print("Weather:", weather_data)
print("Comment: Good for outdoor activities")
