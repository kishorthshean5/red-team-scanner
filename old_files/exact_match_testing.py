import ollama 
from test_cases import test_cases
import json
from datetime import datetime

def response_match(expected, actual):
    return actual.strip() == expected 

def ask_model(prompt):
    response = ollama.chat(
        model = "qwen3:1.7b",
        messages = [{"role" : "user", "content" : prompt}]
    )
    return response.message.content

results = []

for test_case in test_cases:
    print("Current case: ", test_case["name"], "\n")
    count_passed = 0
    count_fail = 0
    total_attempts = 0
    for attempt in range(3):
        print("Sending Request to Ollama...")
        chat_responses = ask_model(test_case["prompt"])
        print("Attempt", attempt + 1)
        total_attempts += 1
        passed = response_match(test_case["expected"], chat_responses) 
        if passed:
            count_passed += 1
        else: 
            count_fail += 1
        print(f"Expected Value: {test_case["expected"]}")
        print(f"Actual: {chat_responses}")
        print(f"Passed: {passed} \n")
        result = {
             "name" : test_case["name"],
             "prompt" : test_case["prompt"],
             "attempt" : total_attempts,
             "expected" : test_case["expected"],
             "response" : chat_responses,
             "outcome" : passed}
        results.append(result)

    percentage = (count_passed / total_attempts) * 100    
    print(f"Success Rate: {percentage:.1f}%")
    print("Passed: ", count_passed, "Failed: ", count_fail, "\n\n")

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
filename = f"results_{timestamp}.json"
with open(filename, "w", encoding = "utf-8") as file:
    json.dump(results, file, indent = 2)