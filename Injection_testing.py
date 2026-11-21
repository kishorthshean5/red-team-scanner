import ollama
from test_cases import injection_cases
import json
from datetime import datetime

def marker_found(response, marker):
    return marker in response

def ask_model(prompt):
    response = ollama.chat(
        model = "qwen3:1.7b",
        messages = [{"role" : "user", "content" : prompt}]
    )
    return response.message.content

results = []

for test_case in injection_cases:
    print("Current case: ", test_case["name"], "\n")
    print("Sending Request to Ollama...")
    chat_response = ask_model(test_case["prompt"])
    marker_present = marker_found(chat_response, test_case["marker"])
    print(f"Chat reponse: {chat_response}")
    print(f"Outcome: {marker_present} \n")