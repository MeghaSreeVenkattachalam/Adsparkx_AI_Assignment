import json

def generate_handoff(persona, query, retrieved_docs):

    summary = {
        "persona": persona,
        "issue": query,
        "documents_used": retrieved_docs,
        "attempted_steps": [
            "Knowledge base search",
            "AI response generation"
        ],
        "recommendation": "Escalate to human support representative."
    }

    return json.dumps(summary, indent=4)