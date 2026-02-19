import re

def enforce_business_rules(draft: str, order: dict) -> str:
    """
    Business rules:
    - Do not generate delivery dates unless explicitly available in order['delivery_date']
    - Do not promise refunds unless order['refund_eligible'] is True
    - Avoid guarantees/commitments
    """
    text = draft.strip()

    # Remove guarantee-like terms
    forbidden = [
        r"\bguarantee\b",
        r"\bdefinitely\b",
        r"\b100%\b",
        r"\bassure\b",
        r"\bwill be delivered by\b",
        r"\byou will receive it by\b",
    ]
    for pat in forbidden:
        text = re.sub(pat, "", text, flags=re.IGNORECASE)

    # Delivery date rule
    if not order.get("delivery_date"):
        text = re.sub(r"([^.]*\b(by|on)\b\s+[A-Za-z]{3,9}\s+\d{1,2}[,.]?\s*\d{0,4}[^.]*\.)", "", text, flags=re.IGNORECASE)
        text = re.sub(r"([^.]*\bby\b\s+\d{1,2}[-/]\d{1,2}[-/]\d{2,4}[^.]*\.)", "", text, flags=re.IGNORECASE)

    # Refund promise rule
    if not order.get("refund_eligible", False):
        text = re.sub(r"([^.]*\brefund\b[^.]*\.)", "", text, flags=re.IGNORECASE)
        text = re.sub(r"\bwe will refund\b", "we can help review refund options", text, flags=re.IGNORECASE)

    # Cleanup
    text = re.sub(r"\s{2,}", " ", text).strip()

    if not text.lower().startswith(("hi", "hello")):
        text = "Hello! " + text

    return text
