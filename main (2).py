import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get the API key from the environment
api_key = os.getenv("GOOGLE_API_KEY")

# Check if the API key is available
if not api_key or api_key == "YOUR_API_KEY_HERE":
    print("Error: GOOGLE_API_KEY not found or not set. Please create a .env file and add your API key.")
    exit()

# Configure the generative AI client
genai.configure(api_key=api_key)

# Create a new generative model
model = genai.GenerativeModel('gemini-1.5-flash')

# Start a chat session
chat = model.start_chat(history=[])

def main():
    """
    Main function to run the chatbot.
    """
    print("Welcome to the AI Chatbot! Type 'exit' or 'quit' to end the conversation.")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Chatbot: Goodbye!")
            break

        try:
            response = chat.send_message(user_input)
            print(f"Chatbot: {response.text}")
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
