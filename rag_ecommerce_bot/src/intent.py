def detect_intent(query):
    q = query.lower()

    # Escalation cases (strong conditions)
    if "refund" in q and ("want" in q or "need" in q or "request" in q):
        return "ESCALATE"
    elif "complaint" in q or "bad" in q or "worst" in q:
        return "ESCALATE"

    # FAQ cases
    elif "what" in q or "how" in q or "when" in q or "policy" in q or "shipping" in q:
        return "FAQ"

    return "UNKNOWN"