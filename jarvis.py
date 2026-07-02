import os
import sys
from dotenv import load_dotenv
from openai import OpenAI

# Load the secret keys from the .env file
load_dotenv()

# Initialize the OpenAI client directly
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

def process_command(command):
    print(f"Processing command: {command}")
    
    # Send to OpenAI for intelligent response
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": command}],
            max_tokens=100
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error connecting to brain: {e}"

def main():
    print("🤖 Jarvis System Initialized...")
    
    # Text-based master loop
    while True:
        try:
            user_input = input("\nYou: ")
            if user_input.lower() in ["exit", "quit", "bye"]:
                print("Jarvis: Goodbye!")
                break
                
            reply = process_command(user_input)
            print(f"Jarvis: {reply}")
            
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    main()