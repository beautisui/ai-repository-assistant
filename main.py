from dotenv import load_dotenv
from google import genai

# Load GEMINI_API_KEY from .env
load_dotenv()

# Initialize the Gemini client
client = genai.Client()

# Send a message to Gemini
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain what an AI agent is in simple terms.",
)

print(response.text)
