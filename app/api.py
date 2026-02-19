from fastapi import APIRouter, Request, HTTPException

from app.schemas import SupportMessageIn, SupportMessageAccepted, SupportMessageStatus
from app.tasks import process_support_message
from app.rate_limit import SimpleRateLimiter
from app.config import settings
from app.celery_app import celery  # <-- use OUR celery instance

router = APIRouter()
limiter = SimpleRateLimiter(settings.RATE_LIMIT_RPS)

@router.post("/support/messages", response_model=SupportMessageAccepted)
def create_support_message(payload: SupportMessageIn, request: Request):
    limiter.check(request)
    try:
        task = process_support_message.apply_async(args=[payload.model_dump()], expires=300)
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Queue unavailable: {type(e).__name__}: {e}")
    return SupportMessageAccepted(status="processing", message_id=task.id)

@router.get("/support/messages/{message_id}", response_model=SupportMessageStatus)
def get_support_message(message_id: str, request: Request):
    limiter.check(request)

    try:
        res = celery.AsyncResult(message_id)  # <-- IMPORTANT FIX
        state = res.state

        if state in ("PENDING", "STARTED", "RETRY"):
            return SupportMessageStatus(message_id=message_id, status="processing")

        if state == "FAILURE":
            return SupportMessageStatus(message_id=message_id, status="failed", error=str(res.result))

        raw = res.result
        if isinstance(raw, dict):
            data = raw
        else:
            data = {"status": "completed", "ai_response": str(raw) if raw is not None else None}

        return SupportMessageStatus(
            message_id=message_id,
            status=data.get("status", "completed"),
            order_id=data.get("order_id"),
            category=data.get("category"),
            ai_response=data.get("ai_response"),
            error=data.get("error"),
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch task result: {type(e).__name__}: {e}")
