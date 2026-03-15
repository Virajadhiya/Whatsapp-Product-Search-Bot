import requests
from flask import Flask, request

from search_products import find_matching_products

app = Flask(__name__)

# 👉 Replace these with your real values from Meta
VERIFY_TOKEN = "my_verify_token"                 # must match what you set in Meta webhook settings
WHATSAPP_TOKEN = "EAAgfZAFIcE08BQL9ubgj5ZCrVrSuUuAadJPEAf9PVcmuBwGy1jN8tYeR0vX41KHhmQrdHmHZCnsYSI79YvmOS0lY7OyQ042nKQVXG7XSiiPKbFwyw6J4eWLM8qihVNZAdJjIXZBY8V774kDt3wp4DhEMjYPIcvVM3VA8LIrlSeYcmwFNqO62UhxS9V9Idm6ZBfmkaZBJq7mVZAhACswdy4tj5xZAX66Nlr5It7utdYzQueXc3JKt6FbZBYKJvYo17BvktPJkYQbmXu3Ge6cgy5EgtoObC0"   # from Meta
PHONE_NUMBER_ID = "894939573703406"    # from Meta


@app.route("/webhook", methods=["GET"])
def verify():
    """
    WhatsApp webhook verification (called by Meta when you first connect the webhook).
    """
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        return challenge, 200
    return "Verification failed", 403


@app.route("/webhook", methods=["POST"])
def webhook():
    """
    Handle incoming WhatsApp messages.
    """
    data = request.get_json()
    # print(data)  # uncomment to debug the payload structure

    try:
        entry = data["entry"][0]
        changes = entry["changes"][0]
        value = changes["value"]
        messages = value.get("messages", [])
        if not messages:
            return "No messages", 200

        msg = messages[0]
        from_number = msg["from"]              # customer's WhatsApp number
        text_body = msg["text"]["body"]        # customer's message text

        products = find_matching_products(text_body)

        if not products:
            # No match → send simple text reply
            fallback = (
                "Sorry, I couldn’t find a product for that query.\n"
                "Please try again with the product name or category."
            )
            send_whatsapp_text(from_number, fallback)
        else:
            # Use first matching product
            p = products[0]
            name = str(p.get("name", "")).strip()
            price = str(p.get("price", "")).strip()
            desc = str(p.get("description", "")).strip()
            image_url = str(p.get("image_url", "")).strip()

            print("DEBUG image_url:", image_url)   # 👈 add this line

            caption = f"{name}\nPrice: ₹{price}\n{desc}"

            if image_url:
                send_whatsapp_image(from_number, image_url, caption=caption)
            else:
                send_whatsapp_text(from_number, caption)


    except Exception as e:
        print("Error handling webhook:", e)

    return "OK", 200


def send_whatsapp_text(to_number: str, text: str):
    """
    Send a simple text message via WhatsApp Cloud API.
    """
    url = f"https://graph.facebook.com/v20.0/{PHONE_NUMBER_ID}/messages"
    headers = {
        "Authorization": f"Bearer {WHATSAPP_TOKEN}",
        "Content-Type": "application/json"
    }
    payload = {
        "messaging_product": "whatsapp",
        "to": to_number,
        "type": "text",
        "text": {"body": text}
    }
    r = requests.post(url, headers=headers, json=payload)
    if r.status_code >= 400:
        print("Error sending text:", r.status_code, r.text)


def send_whatsapp_image(to_number: str, image_url: str, caption: str = ""):
    """
    Send an image with an optional caption via WhatsApp Cloud API.
    """
    url = f"https://graph.facebook.com/v20.0/{PHONE_NUMBER_ID}/messages"
    headers = {
        "Authorization": f"Bearer {WHATSAPP_TOKEN}",
        "Content-Type": "application/json"
    }
    payload = {
        "messaging_product": "whatsapp",
        "to": to_number,
        "type": "image",
        "image": {
            "link": image_url,
            "caption": caption
        }
    }
    r = requests.post(url, headers=headers, json=payload)
    if r.status_code >= 400:
        print("Error sending image:", r.status_code, r.text)


if __name__ == "__main__":
    app.run(port=5000, debug=True)
