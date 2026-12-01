# Testing Documentation

## Testing Environment

- Python
- FastAPI
- SQLite
- Google Gemini
- Swagger UI

## API Testing

The interactive Swagger interface is available at:

    http://127.0.0.1:8000/docs

## Test Cases

| Test | Expected Result |
|---|---|
| Valid support ticket | Successful analysis |
| Duplicate ticket ID | HTTP 409 |
| Empty customer message | HTTP 422 |
| Missing ticket ID | HTTP 422 |
| Billing-related message | Billing classification |
| Retrieve all tickets | Stored tickets returned |
| AI service failure | HTTP 502 |
| Database failure | HTTP 500 |

## Example Test Request

    {
        "ticket_id": "TKT-1001",
        "customer_message": "I cannot access my account."
    }

## Manual Verification

1. Start the FastAPI application.
2. Open Swagger UI.
3. Submit a valid support ticket.
4. Verify the AI-generated analysis.
5. Submit the same ticket ID again.
6. Verify duplicate ticket prevention.
7. Retrieve all tickets.
8. Verify database records.

Note: Test cases should be executed against the application before
being reported as passed.
