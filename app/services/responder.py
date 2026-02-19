from app.services.orders import order_allows_refund
from app.services.rules import enforce_business_rules

def generate_draft_reply(order: dict, customer_message: str, category: str) -> str:
    status = order["status"]
    order_id = order["order_id"]

    carrier = order.get("carrier")
    tracking_id = order.get("tracking_id")
    delivery_date = order.get("delivery_date")

    if category == "shipping":
        if status in ("placed", "packed"):
            draft = (
                f"Thanks for reaching out about order {order_id}. "
                f"Your order is currently '{status}'. We’re preparing it for dispatch. "
                f"If you'd like, I can share the latest status update."
            )
        elif status == "shipped":
            if carrier and tracking_id:
                draft = (
                    f"Thanks for checking in on order {order_id}. "
                    f"It’s marked as 'shipped'. You can track it with {carrier} using tracking ID {tracking_id}. "
                    f"If the tracking doesn’t update for some time, share what you see and we’ll help investigate."
                )
            else:
                draft = (
                    f"Thanks for checking in on order {order_id}. "
                    f"It’s marked as 'shipped'. Tracking details may appear after the next carrier scan."
                )
        elif status == "delivered":
            draft = (
                f"Order {order_id} is marked as 'delivered'. "
                f"If you haven’t received it, please confirm the delivery address and nearby safe-drop locations."
            )
        elif status == "cancelled":
            draft = (
                f"Order {order_id} is marked as 'cancelled'. "
                f"If you still see a charge or need clarification, share the payment method used and we’ll guide you on next steps."
            )
        else:
            draft = (
                f"Thanks for reaching out about order {order_id}. "
                f"Current status is '{status}'. Please share any tracking updates you see so we can help."
            )

        # Mention delivery date ONLY if explicitly present in data
        if delivery_date:
            draft += f" The system shows an expected delivery date of {delivery_date}."

        return draft

    if category == "refund":
        if order_allows_refund(order):
            draft = (
                f"Thanks for your message regarding order {order_id}. "
                f"This order appears eligible for a refund based on its current status ('{status}'). "
                f"Please share the reason (cancellation/return issue), and we’ll help with the next steps."
            )
        else:
            draft = (
                f"Thanks for reaching out regarding a refund for order {order_id}. "
                f"Based on the current status ('{status}'), a refund may not be available automatically. "
                f"Please share more details (damage, missing item, wrong item, or cancellation request) and we’ll review the available options."
            )
        return draft

    return (
        f"Thanks for contacting support about order {order_id}. "
        f"Current status is '{status}'. "
        f"Please share a bit more detail about what you need help with so we can assist quickly."
    )

def generate_compliant_reply(order: dict, customer_message: str, category: str) -> str:
    draft = generate_draft_reply(order, customer_message, category)
    return enforce_business_rules(draft, order)
