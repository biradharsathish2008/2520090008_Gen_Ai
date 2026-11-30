
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Step 1: Find and load .env from the project folder
env_path = Path(__file__).with_name(".env")
load_dotenv(dotenv_path=env_path)

# Step 2: Read Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found! Check your .env file.")

print("Gemini API key loaded successfully!")

# Step 3: Initialize Gemini client
client = genai.Client(api_key=api_key)

# Step 4: Make first LLM call
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="What is Artificial Intelligence? Explain in simple words."
)

# Step 5: Display response
print("\nLLM Response:")
print(response.text) 
