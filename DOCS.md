# API Documentation

## Base URL

```
http://127.0.0.1:8000/
```

---

# 1. Receive Payment Webhook

## Endpoint

```
POST /webhook/payments
```

## Description

Receives payment events from Razorpay webhook.

---

## Headers

```
Content-Type: application/json
X-Razorpay-Signature: <signature>
```

---

## Request Body

```json
{
  "id": "evt_001",
  "event": "payment.authorized",
  "payload": {
    "payment": {
      "entity": {
        "id": "pay_001"
      }
    }
  }
}
```

---

## Success Response

Status Code

```
201 Created
```

Example

```json
{
  "event_id": "evt_001",
  "payment_id": "pay_001",
  "event_type": "payment.authorized"
}
```

---

## Error Responses

### Missing Signature

```
400 Bad Request
```

### Invalid Signature

```
403 Forbidden
```

### Duplicate Event

```
200 OK
```

---

# 2. Get Payment Events

## Endpoint

```
GET /payments/{payment_id}/events
```

Example

```
GET /payments/pay_001/events
```

---

## Success Response

```json
[
    {
        "event_type": "payment.authorized",
        "received_at": "2026-07-01T10:30:00Z"
    }
]
```

---

## Error Response

```
404 Not Found
```

```json
{
    "message": "No events found"
}
```

---

# Security

The webhook request is authenticated using HMAC SHA256.

The request body is hashed using the shared secret.

The generated signature is compared with the signature received in the request header.

If the signatures do not match, the request is rejected with HTTP 403.

---

# Duplicate Handling

The application checks whether an event with the same `event_id` already exists.

If it does, the event is ignored to prevent duplicate processing.
