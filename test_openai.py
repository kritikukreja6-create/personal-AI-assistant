import os
from dotenv import load_dotenv
from openai import OpenAI

# Load the .env file
load_dotenv()

# Read the API key
api_key = os.getenv("OPENAI_API_KEY")

# Check if key was found
if not api_key:
    print("❌ API key NOT found! Check your .env file")
else:
    print(f"✅ API key found! Starts with: {api_key[:8]}...")

# Try sending a test message
try:
    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": "Say hello in one sentence"}
        ],
        max_tokens=50
    )
    print("✅ OpenAI connected successfully!")
    print(f"Response: {response.choices[0].message.content}")

except Exception as e:
    print(f"❌ OpenAI Error: {e}")