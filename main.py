from fastapi import FastAPI
from app.routes.tickets import router as tickets_router

app = FastAPI(
    title="AI Support Ticket Intelligence System",
    description="An AI-powered API for analysing customer support tickets",
    version="1.0.0"
)

app.include_router(tickets_router, prefix="/api/tickets", tags=["Tickets"])


@app.get("/")
def home():
    return {
        "message": "AI Support Ticket Intelligence System is running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
