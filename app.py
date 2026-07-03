import uiautomator2 as u2
import time
import re

TARGET_CODE = "6767"
MAX_TRIES = 10000
DELAY = 0.005

d = u2.connect()

def get_current_code():
    el = d(className="android.widget.TextView", textMatches=r"^\d{4}$")
    if el.exists:
        return el.get_text()
    return None

def click_regenerate():
    # Der Button ist der klickbare Container, der den Text enthält
    d(textContains="Anderen Schlüssel anfordern").click()

for attempt in range(1, MAX_TRIES + 1):
    current = get_current_code()
    print(f"Attempt {attempt}: {current}")

    if current == TARGET_CODE:
        print(f"🎉 Hit after {attempt} attempts!")
        break

    if current is None:
        print("⚠️ Code element not found – Wrong screen? Aborting.")
        break

    click_regenerate()
    time.sleep(DELAY)
else:
    print("Desired code not found – Limit reached.")