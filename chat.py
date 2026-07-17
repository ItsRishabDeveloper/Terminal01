import os
import sys
import time
from google import genai
from google.genai.errors import APIError

# 1. Verify API key
if not os.environ.get("GEMINI_API_KEY"):
    print("Error: GEMINI_API_KEY environment variable not set.")
    sys.exit(1)

client = genai.Client()

# Define models: Primary and a faster, high-availability fallback
PRIMARY_MODEL = "gemini-3.5-flash"
FALLBACK_MODEL = "gemini-3.1-flash-lite"

print("--- Initializing Gemini Terminal Chat ---")

# Attempt to initialize the chat session with the primary model
try:
    chat = client.chats.create(model=PRIMARY_MODEL)
    active_model = PRIMARY_MODEL
    print(f"Connected successfully using: {PRIMARY_MODEL}")
except APIError as e:
    if e.code == 503:
        print(f"\n[System] {PRIMARY_MODEL} is overloaded. Falling back to {FALLBACK_MODEL}...")
        chat = client.chats.create(model=FALLBACK_MODEL)
        active_model = FALLBACK_MODEL
    else:
        print(f"Failed to initialize: {e}")
        sys.exit(1)

print("Type 'exit' or 'quit' to end the conversation.\n")

while True:
    try:
        user_input = input("You: ")
        if user_input.strip().lower() in ['exit', 'quit']:
            print("Goodbye.")
            break
            
        if not user_input.strip():
            continue

        # Send the message
        response = chat.send_message(user_input)
        print(f"\nGemini ({active_model}): {response.text}\n")
        
    except KeyboardInterrupt:
        print("\nGoodbye.")
        break
    except APIError as e:
        # If the active model suddenly spikes and hits a 503 mid-chat
        if e.code == 503 and active_model == PRIMARY_MODEL:
            print(f"\n[System] {PRIMARY_MODEL} just timed out. Switching session to {FALLBACK_MODEL}...")
            try:
                # Re-initialize mid-session with fallback
                chat = client.chats.create(model=FALLBACK_MODEL)
                active_model = FALLBACK_MODEL
                response = chat.send_message(user_input)
                print(f"\nGemini ({active_model}): {response.text}\n")
            except Exception as fallback_err:
                print(f"\nBoth models are currently unavailable: {fallback_err}\n")
        else:
            print(f"\nAPI Error ({e.code}): {e.message}\n")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}\n")