import os
from dotenv import load_dotenv
from google import genai

# Load .env
load_dotenv()

# Get API Key
api_key = os.getenv("GEMINI_API_KEY")

# Create Gemini Client
client = genai.Client(api_key=api_key)

# Ask Gemini
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Say hello to Megha and wish her luck for her AI assignment."
)

print(response.text)