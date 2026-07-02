import os
import sys
from test_openai import client  # Reusing your working OpenAI client connection
# Import your custom action modules
# from actions import app_control, system_control, web_search

def process_command(command):
    print(f"Processing command: {command}")
    # This is where your routing logic will live!
    # e.g., if "open youtube" in command: actions.app_control.open_youtube()
    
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
    
    # For now, a simple text-based loop so recruiters see the entry point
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