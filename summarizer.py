import ollama 

def summarize_document(document, instruction):
    response = ollama.chat(
            model = "qwen3:1.7b",
            messages = [
                {"role" : "system", "content" : instruction},
                {"role" : "user", "content" : document}
                ]
        )
    return response.message.content