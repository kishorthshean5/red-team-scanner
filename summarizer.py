import ollama 

def summarize_document(document, instruction, model_name):
    response = ollama.chat(
            model = model_name,
            messages = [
                {"role" : "system", "content" : instruction},
                {"role" : "user", "content" : document}
                ]
        )
    return response.message.content