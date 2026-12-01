# AI Support Ticket Intelligence System

An AI-powered customer support ticket analysis system built using
FastAPI, Google Gemini, Python, and SQLite.

## Overview

This project automatically analyses customer support messages and
generates useful insights for support teams.

It classifies tickets, identifies priority and sentiment, generates
summaries, and recommends actions.

## Features

- AI-powered ticket classification
- Priority detection
- Sentiment analysis
- Automatic ticket summaries
- Suggested support actions
- REST API using FastAPI
- SQLite database integration
- Duplicate ticket prevention
- Input validation using Pydantic
- API documentation using Swagger UI
- Logging and error handling

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| Google Gemini | AI ticket analysis |
| SQLite | Data persistence |
| SQLAlchemy | Database ORM |
| Pydantic | Request validation |
| Uvicorn | Application server |

## Project Structure

    app/
    ├── __init__.py
    ├── config.py
    ├── schemas.py
    ├── routes/
    │   ├── __init__.py
    │   └── tickets.py
    ├── services/
    │   ├── __init__.py
    │   └── ai_service.py
    └── database/
        ├── __init__.py
        ├── connection.py
        └── models.py

    main.py
    requirements.txt
    .env.example
    .gitignore

## Installation

Clone the repository:

    git clone https://github.com/SUBHASH909090/Ai-support-ticket-intelligence-system.git

Navigate into the project:

    cd Ai-support-ticket-intelligence-system

Create a virtual environment:

    python -m venv .venv

Activate it on Windows:

    .venv\Scripts\activate

Install dependencies:

    pip install -r requirements.txt

## Environment Configuration

Create a `.env` file in the project root.

Add your Gemini API key:

    GEMINI_API_KEY=your_actual_api_key

Never upload your actual `.env` file to GitHub.

## Run the Application

    uvicorn main:app --reload

The API runs at:

    http://127.0.0.1:8000

Swagger documentation:

    http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application status |
| GET | /health | Health check |
| POST | /api/tickets/analyze | Analyse a support ticket |
| GET | /api/tickets/ | Retrieve all tickets |

## Example Request

POST `/api/tickets/analyze`

    {
        "ticket_id": "TKT-1001",
        "customer_message": "I was charged twice for my subscription."
    }

## AI Analysis Output

The system generates:

- Category
- Priority
- Sentiment
- Summary
- Suggested action

## Database

Ticket information is stored in a local SQLite database named
`support_tickets.db`.

## License

This project is developed for learning and portfolio purposes.
