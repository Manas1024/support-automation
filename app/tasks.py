from app.celery_app import celery
from app.services.orders import get_order
from app.services.categorizer import categorize
from app.services.responder import generate_compliant_reply

@celery.task(bind=True)
def process_support_message(self, payload: dict) -> dict:
    order_id = payload.get("order_id")
    customer_message = payload.get("customer_message", "")

    order = get_order(order_id)
    if not order:
        return {
            "status": "failed",
            "order_id": order_id,
            "category": None,
            "ai_response": None,
            "error": f"Order '{order_id}' not found."
        }

    category = categorize(customer_message)
    ai_response = generate_compliant_reply(order, customer_message, category)

    return {
        "status": "completed",
        "order_id": order_id,
        "category": category,
        "ai_response": ai_response,
        "error": None
    }
