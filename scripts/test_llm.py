import os
from dotenv import load_dotenv
from google import genai

# Read the settings from your .env file
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3.6-flash")

print("Model being tested:", model)

if not api_key:
    print("PROBLEM: GEMINI_API_KEY was not found. Check your .env file.")
else:
    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=model,
            contents="Reply with the single word OK",
        )
        print("SUCCESS. The model replied:", response.text)
    except Exception as e:
        print("FAILED. Full error below:")
        print(type(e).__name__, "-", e)