import os
import sys
from google import genai

# 1. Verify API key exists
if not os.environ.get("GEMINI_API_KEY"):
    print("Error: GEMINI_API_KEY environment variable not set.")
    print("Run: export GEMINI_API_KEY='your_key'")
    sys.exit(1)

# 2. Initialize the client (it automatically picks up the environment variable)
client = genai.Client()

# 3. Start a chat session using the standard recommended model
# Using gemini-2.5-flash for fast, efficient terminal responses
chat = client.chats.create(model="gemini-2.5-flash")

print("--- Gemini Terminal Chat Initialized ---")
print("Type 'exit' or 'quit' to end the conversation.\n")

# 4. Chat loop
while True:
    try:
        user_input = input("You: ")
        if user_input.strip().lower() in ['exit', 'quit']:
            print("Goodbye.")
            break
            
        if not user_input.strip():
            continue

        # Send message to the chat session
        response = chat.send_message(user_input)
        print(f"\nGemini: {response.text}\n")
        
    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully
        print("\nGoodbye.")
        break
    except Exception as e:
        print(f"\nAn error occurred: {e}\n")