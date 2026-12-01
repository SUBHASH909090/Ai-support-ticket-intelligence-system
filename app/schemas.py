from pydantic import BaseModel, Field, ConfigDict


class TicketRequest(BaseModel):
    ticket_id: str = Field(..., min_length=1)
    customer_message: str = Field(..., min_length=1)


class TicketResponse(BaseModel):
    ticket_id: str
    customer_message: str
    category: str
    priority: str
    sentiment: str
    summary: str
    suggested_action: str

    model_config = ConfigDict(from_attributes=True)
