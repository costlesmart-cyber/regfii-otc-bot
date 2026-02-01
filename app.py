import requests
import time
import random
from datetime import datetime

# === CONFIG ===
BOT_TOKEN = "8420433942:AAGg5kXaopyMt9qQX1Vvh1T6iGlI7I4sxKs"
CHAT_ID = "1799521856"

PAIRS = [
    "EUR/USD OTC",
    "GBP/USD OTC",
    "USD/JPY OTC",
    "EUR/GBP OTC",
    "AUD/USD OTC"
]

EXPIRIES = ["1 Minute", "5 Minutes"]


def send_signal(pair, direction, expiry, confidence):
    message = f"""
📊 REGFII OTC SIGNAL

Pair: {pair}
Direction: {direction}
Expiry: {expiry}
Confidence: {confidence}%

Trade now on Pocket Option.
"""

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }

    requests.post(url, data=payload)


def generate_signal():
    pair = random.choice(PAIRS)
    direction = random.choice(["CALL ⬆", "PUT ⬇"])
    expiry = random.choice(EXPIRIES)
    confidence = random.randint(75, 95)

    send_signal(pair, direction, expiry, confidence)


print("Regfii OTC Signal Bot Running...")

while True:
    generate_signal()
    time.sleep(random.randint(60, 120))  # signals every 1–2 minutes
