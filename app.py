# import google.generativeai as genai
#
# API_KEY = "AIzaSyDCAVg9pnsBXeNiyczatu7JLv-7IskEjXk"
# genai.configure(api_key=API_KEY)
#
# model = genai.GenerativeModel("Gemini-2.0-flash")
# chat = model.start_chat()
#
# print("Chat with Gemini! type 'exit' to quit.")
# while True:
#     user_input = input("You: ")
#     if user_input.lower() == "exit":
#         break
#     response = chat.send_message(user_input)
#     print("Gemini:", response.text)
# import os
# import google.generativeai as genai
#
# # Get API key from environment variable (recommended)
# API_KEY = os.getenv("AIzaSyDCAVg9pnsBXeNiyczatu7JLv-7IskEjXk")
#
# if not API_KEY:
#     raise ValueError("API key not found. Please set GOOGLE_API_KEY environment variable.")
#
# # Configure the client
# genai.configure(api_key=API_KEY)
#
# # Choose a valid Gemini model
# model = genai.GenerativeModel("gemini-1.5-flash")
#
# # Start a chat session
# chat = model.start_chat()
#
# print("🤖 Chat with Gemini! (type 'exit' to quit)\n")
#
# while True:
#     try:
#         user_input = input("You: ")
#         if user_input.lower() in ["exit", "quit"]:
#             print("👋 Goodbye!")
#             break
#
#         response = chat.send_message(user_input)
#         print("Gemini:", response.text)
#
#     except Exception as e:
#         print("⚠️ Error:", str(e))

# import os
# import google.generativeai as genai
#
# # First try environment variable
# API_KEY = os.getenv("GOOGLE_API_KEY")
#
# # Fallback to hardcoded key if not set
# if not API_KEY:
#     API_KEY = "AIzaSyDCAVg9pnsBXeNiyczatu7JLv-7IskEjXk"   # <-- put your key here as backup
#
# if not API_KEY or API_KEY.strip() == "":
#     raise ValueError("❌ No API key found. Please set GOOGLE_API_KEY or add it in the code.")
#
# # Configure the client
# genai.configure(api_key=API_KEY)
#
# # Choose a valid Gemini model
# model = genai.GenerativeModel("gemini-1.5-flash")
#
# # Start a chat session
# chat = model.start_chat()
#
# print("🤖 Chat with Gemini! (type 'exit' to quit)\n")
#
# while True:
#     try:
#         user_input = input("You: ")
#         if user_input.lower() in ["exit", "quit"]:
#             print("👋 Goodbye!")
#             break
#
#         response = chat.send_message(user_input)
#         print("Gemini:", response.text)
#
#     except Exception as e:
#         print("⚠️ Error:", str(e))

import os
import google.generativeai as genai

# First try environment variable
API_KEY = os.getenv("GOOGLE_API_KEY")

# Fallback to hardcoded key if not set
if not API_KEY:
    API_KEY = "AIzaSyDCAVg9pnsBXeNiyczatu7JLv-7IskEjXk"   # <-- your backup key

if not API_KEY or API_KEY.strip() == "":
    raise ValueError("❌ No API key found. Please set GOOGLE_API_KEY or add it in the code.")

# Configure the client
genai.configure(api_key=API_KEY)

# Choose a valid Gemini model
model = genai.GenerativeModel("gemini-1.5-flash")

# Start a chat session
chat = model.start_chat()

print("🤖 Chat with Gemini! (type 'exit' to quit)\n")

while True:
    try:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("👋 Goodbye!")
            break

        response = chat.send_message(user_input)
        print("Gemini:", response.text)

    except Exception as e:
        print("⚠️ Error:", str(e))
