# WhatsApp Code Automator

A Python automation script that automatically searches for specific WhatsApp verification codes by simulating button clicks and comparing code values.

## Features

- Automated code detection and comparison
- Regenerate button clicking automation
- Configurable target code and retry limits
- Real-time attempt logging

## Requirements

- Python 3.6+
- Android device with WhatsApp installed
- `uiautomator2` library for Android UI automation

## Installation

1. Install the required dependencies:

```bash
pip install -r requirements.txt
```

2. Connect your Android device via ADB (Android Debug Bridge)

## Configuration

Before running the script, configure the following variables in `app.py`:

- `TARGET_CODE`: The 4-digit code you want to search for (default: "6767")
- `MAX_TRIES`: Maximum number of attempts (default: 10000)
- `DELAY`: Delay between attempts in seconds (default: 0.005)

## Important: Language Adaptation

The script contains a hardcoded German text string for the button interaction:

```python
d(textContains="Anderen Schlüssel anfordern").click()
```

**You must change this text according to your device's language:**

- **German**: `"Anderen Schlüssel anfordern"` (Request another key)
- **English**: `"Request new code"` or `"Request another code"`
- **Spanish**: `"Solicitar otro código"`
- **French**: `"Demander un autre code"`
- **Portuguese**: `"Solicitar outro código"`

Simply replace the text in line 19 with the corresponding button text in your language.

## Usage

Run the script with:

```bash
python app.py
```

The script will continuously attempt to find the target code and display progress for each attempt.

## Output

- ✅ Shows each attempt number and current code
- 🎉 Displays success message when target code is found
- ⚠️ Alerts if the code element cannot be found
- 📊 Reports when the attempt limit is reached

## License

MIT
