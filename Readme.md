# WhatsApp Product Search Bot

A Python-based WhatsApp chatbot that allows users to search products directly through WhatsApp messages.
The bot connects with **Meta WhatsApp Cloud API**, reads product data from **Google Sheets**, and sends matching product details including **price, description, and image**.

---

## 🚀 Features

* 📩 Receives customer messages via WhatsApp webhook
* 🔎 Searches products from Google Sheets
* 🖼 Sends product image with caption
* 💬 Sends fallback text when no product is found
* ☁ Uses WhatsApp Cloud API for messaging
* 📊 Google Sheets used as lightweight product database

---

## 🛠 Tech Stack

* Python
* Flask
* Requests
* gspread
* Google Service Account Credentials
* WhatsApp Cloud API
* Google Sheets API

---

## 📂 Project Structure

```bash
whatsapp-bot/
│── app.py                # Main Flask application and webhook handling
│── search_products.py    # Product matching logic
│── sheets_client.py      # Google Sheets connection
│── requirements.txt      # Python dependencies
│── service-account.json  # Google credentials (keep private)
│── .env                  # Environment variables (recommended)
```

---

## ⚙ How It Works

1. User sends a product query on WhatsApp
2. WhatsApp webhook sends message to Flask server
3. Bot reads product data from Google Sheets
4. Matching product is searched using keywords
5. Bot replies with:

   * Product name
   * Price
   * Description
   * Image (if available)

---

## 🔍 Product Search Logic

The bot checks:

* product name
* tags
* description

and returns the first matching available product.

Example:

```python
red shoes
```

If found:

```text
Red Shoes
Price: ₹999
Comfortable sports shoes
```

---

## 📄 Google Sheet Format

Your Google Sheet should contain columns like:

| name      | price | description              | tags             | image_url  | available |
| --------- | ----- | ------------------------ | ---------------- | ---------- | --------- |
| Red Shoes | 999   | Comfortable sports shoes | shoes sports red | image-link | yes       |

Only rows with:

```text
available = yes
```

are returned.

---

## 🔐 Environment Variables (Recommended)

Instead of hardcoding credentials, store them in `.env`

```env
VERIFY_TOKEN=your_verify_token
WHATSAPP_TOKEN=your_whatsapp_token
PHONE_NUMBER_ID=your_phone_number_id
SPREADSHEET_ID=your_sheet_id
```

---

## ▶ Run Locally

### Install dependencies

```bash
pip install -r requirements.txt
```

### Start server

```bash
python app.py
```

---

## 🌐 Webhook Setup

Expose local server using ngrok:

```bash
ngrok http 5000
```

Use generated URL in Meta webhook settings:

```bash
https://your-ngrok-url/webhook
```

---

## 📌 API Endpoints

### Webhook Verification

```bash
GET /webhook
```

### Incoming Messages

```bash
POST /webhook
```

---

## ⚠ Important Security Note

Before uploading to GitHub:

Remove:

* `service-account.json`
* `.env`
* hardcoded tokens in `app.py`

Add them to `.gitignore`

```bash
.env
service-account.json
venv/
```

---

## 📈 Future Improvements

* Multiple product suggestions
* Better NLP search
* Category filtering
* Order placement
* Database integration
* Admin dashboard

---

## 👨‍💻 Author

Built as a WhatsApp product assistant using Python and Google Sheets integration.
