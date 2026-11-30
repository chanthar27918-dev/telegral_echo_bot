import os
import requests
from flask import Flask, request

app = Flask(__name__)

TOKEN = os.environ["BOT_TOKEN"]
URL = f"https://api.telegram.org/bot{TOKEN}"

@app.route("/")
def home():
    return "Bot is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    message = data.get("message")

    if message:
        chat_id = message["chat"]["id"]
        message_id = message["message_id"]

        requests.post(
            f"{URL}/copyMessage",
            json={
                "chat_id": chat_id,
                "from_chat_id": chat_id,
                "message_id": message_id
            }
        )

    return "OK" requests.post(
    f"{URL}/setWebhook",
    json={
        "url": os.environ["RENDER_EXTERNAL_URL"] + "/webhook"
    }
    )
