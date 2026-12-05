from dotenv import load_dotenv
from openai import OpenAI

# Load the API key from .env
load_dotenv()

# Connect to OpenAI
client = OpenAI()

# Send a small test request
response = client.responses.create(
    model="gpt-6-luna",
    input="Introduce yourself as the AI assistant for StudyBot in one sentence."
)

# Display the AI response
print("\nStudyBot AI Response:")
print(response.output_text)