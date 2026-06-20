from src.classifier import classify_persona
from src.vector_store import retrieve_chunks
from src.generator import generate_response
from src.escalator import should_escalate
from src.handoff import generate_handoff

print("="*60)
print("Adsparkx Persona-Adaptive Customer Support Agent")
print("="*60)

while True:

    print()
    query = input("Customer: ")

    if query.lower() == "exit":
        break

    # Persona Detection
    persona_result = classify_persona(query)
    persona = persona_result["persona"]

    # RAG Retrieval
    retrieved_docs = retrieve_chunks(query)

    # Escalation Check
    escalate = should_escalate(query, retrieved_docs)

    print()
    print("Detected Persona:")
    print(persona)

    print()
    print("Retrieved Sources:")

    sources = []

    for doc in retrieved_docs:
        print("-", doc["source"])
        sources.append(doc["source"])

    print()

    if escalate:

        print("ESCALATION STATUS:")
        print("Escalated to Human Agent")

        print()

        handoff = generate_handoff(
            persona,
            query,
            sources
        )

        print("HANDOFF SUMMARY")
        print(handoff)

    else:

        result = generate_response(
            query,
            persona,
            retrieved_docs
        )

        print("AI RESPONSE")
        print(result["response"])

        print()

        print("ESCALATION STATUS:")
        print("No Escalation")