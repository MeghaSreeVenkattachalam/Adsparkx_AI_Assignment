import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def classify_persona(user_message):

    schema = {
        "type": "OBJECT",
        "properties": {
            "persona": {
                "type": "STRING",
                "enum": [
                    "Technical Expert",
                    "Frustrated User",
                    "Business Executive"
                ]
            },
            "confidence": {
                "type": "NUMBER"
            },
            "reasoning": {
                "type": "STRING"
            }
        },
        "required": [
            "persona",
            "confidence",
            "reasoning"
        ]
    }

    system_prompt = """
You are a customer support persona classifier.

Classify into exactly one:

1. Technical Expert
2. Frustrated User
3. Business Executive

Return JSON only.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_message,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            response_mime_type="application/json",
            response_schema=schema,
            temperature=0.1
        )
    )

    return json.loads(response.text)


if __name__ == "__main__":

    msg = input("Enter message: ")

    result = classify_persona(msg)

    print("\nResult:\n")

    print(json.dumps(result, indent=4))