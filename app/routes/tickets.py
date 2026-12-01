import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.database.connection import get_db
from app.database.models import SupportTicket
from app.schemas import TicketRequest
from app.services.ai_service import analyze_ticket

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/analyze")
def analyze_support_ticket(
    request: TicketRequest,
    db: Session = Depends(get_db)
):
    try:
        existing_ticket = db.query(SupportTicket).filter(
            SupportTicket.ticket_id == request.ticket_id
        ).first()

        if existing_ticket:
            raise HTTPException(
                status_code=409,
                detail="Ticket already exists"
            )

        ai_result = analyze_ticket(request.customer_message)

        ticket = SupportTicket(
            ticket_id=request.ticket_id,
            customer_message=request.customer_message,
            category=ai_result["category"],
            priority=ai_result["priority"],
            sentiment=ai_result["sentiment"],
            summary=ai_result["summary"],
            suggested_action=ai_result["suggested_action"]
        )

        db.add(ticket)
        db.commit()
        db.refresh(ticket)

        return {
            "message": "Ticket analyzed successfully",
            "ticket": {
                "ticket_id": ticket.ticket_id,
                "customer_message": ticket.customer_message,
                "category": ticket.category,
                "priority": ticket.priority,
                "sentiment": ticket.sentiment,
                "summary": ticket.summary,
                "suggested_action": ticket.suggested_action
            }
        }

    except HTTPException:
        raise

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Database operation failed")
        raise HTTPException(
            status_code=500,
            detail="Database operation failed"
        )

    except Exception:
        logger.exception("Ticket analysis failed")
        raise HTTPException(
            status_code=502,
            detail="AI ticket analysis failed"
        )


@router.get("/")
def get_all_tickets(db: Session = Depends(get_db)):

    tickets = db.query(SupportTicket).all()

    return [
        {
            "ticket_id": ticket.ticket_id,
            "customer_message": ticket.customer_message,
            "category": ticket.category,
            "priority": ticket.priority,
            "sentiment": ticket.sentiment,
            "summary": ticket.summary,
            "suggested_action": ticket.suggested_action,
            "created_at": ticket.created_at
        }
        for ticket in tickets
    ]
