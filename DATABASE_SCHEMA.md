# Database Schema

## Database

SQLite

Database filename:

    support_tickets.db

## Table: support_tickets

| Column | Type | Description |
|---|---|---|
| id | Integer | Primary key |
| ticket_id | String | Unique ticket identifier |
| customer_message | Text | Original customer message |
| category | String | Ticket classification |
| priority | String | Ticket priority |
| sentiment | String | Customer sentiment |
| summary | Text | AI-generated summary |
| suggested_action | Text | Recommended support action |
| created_at | DateTime | Record creation timestamp |

## Constraints

- `id` is the primary key.
- `ticket_id` is unique and cannot be null.
- Customer message cannot be null.
- Classification and analysis fields cannot be null.

## Data Flow

1. API receives a customer support ticket.
2. Pydantic validates the request.
3. Duplicate ticket IDs are checked.
4. Google Gemini analyses the message.
5. SQLAlchemy stores the result in SQLite.
6. API returns the analysis response.
