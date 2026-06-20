from src.classifier import classify_persona
from src.vector_store import retrieve_chunks
from src.generator import generate_response

query = input("Enter question: ")

persona_result = classify_persona(query)

persona = persona_result["persona"]

docs = retrieve_chunks(query)

answer = generate_response(
    query,
    persona,
    docs
)

print("\n===================")
print("PERSONA:")
print(persona)

print("\nSOURCES:")
for s in answer["sources"]:
    print("-", s)

print("\nAI RESPONSE:")
print(answer["response"])