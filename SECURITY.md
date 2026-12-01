# Security Documentation

## API Key Management

- Gemini API keys are stored in environment variables.
- Actual API keys must never be committed to GitHub.
- `.env` is excluded through `.gitignore`.
- `.env.example` contains only a placeholder.

## Input Validation

- Pydantic validates incoming request data.
- Ticket IDs and customer messages must not be empty.
- Customer messages are treated as input data in the AI prompt.

## Database Security

- SQLAlchemy ORM is used for database operations.
- Ticket IDs have a uniqueness constraint.
- Database errors are handled with transaction rollback.

## Error Handling

- Duplicate tickets return HTTP 409.
- Invalid requests return HTTP 422.
- Database failures return HTTP 500.
- AI analysis failures return HTTP 502.

## Recommendations

- Use HTTPS when deploying publicly.
- Restrict access to API credentials.
- Rotate exposed API keys immediately.
- Add authentication and rate limiting before public production deployment.
