from pydantic import BaseModel, Field

class SupportMessageIn(BaseModel):
    order_id: str = Field(..., examples=["ORD123"])
    customer_message: str = Field(..., examples=["Where is my order? It’s been 5 days."])

class SupportMessageAccepted(BaseModel):
    status: str = "processing"
    message_id: str

class SupportMessageStatus(BaseModel):
    message_id: str
    status: str  # processing | completed | failed
    order_id: str | None = None
    category: str | None = None
    ai_response: str | None = None
    error: str | None = None
