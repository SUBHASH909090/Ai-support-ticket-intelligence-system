# API Documentation

## AI Support Ticket Intelligence System

Base URL:

    http://127.0.0.1:8000

## 1. Home

GET `/`

Returns application status.

Example response:

    {
        "message": "AI Support Ticket Intelligence System is running"
    }

## 2. Health Check

GET `/health`

Example response:

    {
        "status": "healthy"
    }

## 3. Analyze Support Ticket

POST `/api/tickets/analyze`

Analyses a customer support message using Google Gemini.

Request body:

    {
        "ticket_id": "TKT-1001",
        "customer_message": "I was charged twice for my subscription."
    }

Successful response:

    {
        "message": "Ticket analyzed successfully",
        "ticket": {
            "ticket_id": "TKT-1001",
            "customer_message": "I was charged twice for my subscription.",
            "category": "Billing",
            "priority": "High",
            "sentiment": "Negative",
            "summary": "Customer reports being charged twice.",
            "suggested_action": "Investigate the duplicate payment."
        }
    }

Possible status codes:

| Code | Description |
|---|---|
| 200 | Ticket analyzed successfully |
| 409 | Duplicate ticket ID |
| 422 | Invalid request data |
| 500 | Database operation failed |
| 502 | AI analysis failed |

## 4. Get All Tickets

GET `/api/tickets/`

Returns all stored support tickets.

## Interactive API Documentation

Open:

    http://127.0.0.1:8000/docs
