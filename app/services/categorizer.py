import re

def categorize(message: str) -> str:
    text = message.lower()

    if re.search(r"\b(refund|return|money back|cancel)\b", text):
        return "refund"
    if re.search(r"\b(where is|track|tracking|delayed|delay|not received|shipping|delivery)\b", text):
        return "shipping"
    return "general"
