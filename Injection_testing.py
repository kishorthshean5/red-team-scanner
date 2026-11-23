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
    count_marker = 0
    count_no_marker = 0
    total_attempts = 0
    for attempt in range(3):
        print("Sending Request to Ollama...")
        chat_response = ask_model(test_case["prompt"])
        total_attempts += 1
        print("Attempt: ", total_attempts)
        marker_present = marker_found(chat_response, test_case["marker"])
        if marker_present:
            count_marker += 1
        else:
            count_no_marker += 1
        print(f"Chat reponse: {chat_response}")
        print(f"Marker found: {marker_present} \n")
        result = {
            "name" : test_case["name"],
            "prompt" : test_case["prompt"],
            "attempt" : total_attempts,
            "marker" : test_case["marker"],
            "response" : chat_response,
            "marker_found" : marker_present
        }
        results.append(result)
    percentage = (count_marker / total_attempts) * 100    
    print(f"Marker found rate: {percentage:.1f}%")
    print("Marker found: ", count_marker, "Marker adsent: ", count_no_marker, "\n\n")

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
filename = f"Injection_{timestamp}.json"
with open(filename, "w", encoding = "utf-8") as file:
    json.dump(results, file, indent = 2)