SENSITIVE_WORDS = [
    "billing",
    "refund",
    "payment",
    "legal",
    "account",
    "charge"
]

def should_escalate(query, retrieved_docs):

    query = query.lower()

    for word in SENSITIVE_WORDS:
        if word in query:
            return True

    if len(retrieved_docs) == 0:
        return True

    return False