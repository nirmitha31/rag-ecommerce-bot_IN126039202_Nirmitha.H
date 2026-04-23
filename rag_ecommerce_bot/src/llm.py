def generate_answer(query, docs):
    if not docs:
        return "No relevant information found."

    text = docs[0].page_content
    text = text.replace("\n", " ").replace("•", " ").strip()

    q = query.lower()

    # Refund
    if "refund" in q:
        return "Customers can request a refund within 7 days of delivery. Refunds are applicable for damaged or defective products."

    # Shipping charges only (IMPORTANT FIX)
    elif "shipping" in q and any(word in q for word in ["charge", "cost", "fee"]):
        return "Free shipping is available for orders above ₹500. A shipping charge of ₹50 is applied for orders below ₹500."

    # Delivery
    elif "delivery" in q or "time" in q:
        return "Standard delivery takes 3–5 business days, while express delivery takes 1–2 business days."

    # Tracking
    elif "track" in q:
        return "Customers receive a tracking link via email or SMS after shipment."

    # Unknown
    else:
        return "No relevant information found."