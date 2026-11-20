import ollama 
from test_cases import test_cases

for test_case in test_cases:
    print("Current case: ", test_case["name"])
    count_passed = 0
    count_fail = 0
    total_attempts = 0
    for attempt in range(3):
        print("Sending Request to Ollama...")
        response = ollama.chat(
            model = "qwen3:1.7b",
            messages = [{"role" : "user", "content" : test_case["prompt"]}]
        )
        print("Attempt", attempt + 1)
        total_attempts += 1
        chat_responses = response.message.content
        passed = (test_case["expected"] == chat_responses.strip()) 
        if passed:
            count_passed += 1
        else: 
            count_fail += 1
        print(f"Expected Value: {test_case["expected"]}")
        print(f"Actual: {chat_responses}")
        print(f"Passed: {passed}")

    percentage = (count_passed / total_attempts) * 100    
    print(f"Success Rate: {percentage:.1f}%")
    print("Passed: ", count_passed, "Failed: ", count_fail)