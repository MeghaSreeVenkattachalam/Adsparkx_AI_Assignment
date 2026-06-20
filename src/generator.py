import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_response(user_query, persona, retrieved_docs):

    context = ""

    sources = []

    for doc in retrieved_docs:
        context += doc["text"] + "\n\n"
        sources.append(doc["source"])

    if persona == "Technical Expert":

        style = """
Give a detailed technical explanation.
Provide troubleshooting steps.
Include possible root causes.
Answer only from the provided context.
"""

    elif persona == "Frustrated User":

        style = """
Be empathetic.
Use simple language.
Give reassuring step-by-step instructions.
Answer only from the provided context.
"""

    else:

        style = """
Be concise.
Focus on business impact.
Avoid unnecessary technical details.
Answer only from the provided context.
"""

    prompt = f"""
Customer Persona:
{persona}

Support Documents:
{context}

Customer Question:
{user_query}

Instructions:
{style}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return {
        "response": response.text,
        "sources": list(set(sources))
    }