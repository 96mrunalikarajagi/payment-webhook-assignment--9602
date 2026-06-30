# Payment Webhook Assignment

## Overview

This project implements a payment webhook service using Django and Django REST Framework.

Features:

- Receives payment webhook events
- Verifies HMAC SHA256 signature
- Prevents duplicate webhook processing
- Stores payment events in the database
- Retrieves payment events by payment ID
- Stores complete webhook payload

---

## Tech Stack

- Python 3.x
- Django
- Django REST Framework
- SQLite

---

## Installation

Clone the repository

```bash
git clone <your-github-repository-url>
```

Go to project directory

```bash
cd payment_webhook
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

Run the server

```bash
python manage.py runserver
```

Server starts at

```
http://127.0.0.1:8000/
```

---

## API Endpoints

### POST Webhook

```
POST /webhook/payments
```

### GET Payment Events

```
GET /payments/{payment_id}/events
```

---

## Database

PaymentEvent

- event_id
- payment_id
- event_type
- payload
- received_at

---

## Security

- HMAC SHA256 signature verification
- Duplicate event detection
- Invalid signature returns 403 Forbidden
