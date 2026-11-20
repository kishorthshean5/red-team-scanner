# Red Team Scanner

A local FastAPI service that forwards chat messages to Ollama. The project also includes a script that checks model responses against simple expected outputs.

## Run locally

With Python and Ollama installed and Ollama running, run these commands from the project directory. Create and activate a virtual environment before installing the dependencies.

```sh
python -m pip install -r docs/requirements.txt
ollama pull qwen3:1.7b
python -m uvicorn main:app
```

Open `http://127.0.0.1:8000/docs` to try `POST /chat` with a JSON body such as `{"message": "Hello"}`. Use `GET /health` to check that the API is running.

To run the response checks while Ollama is running, use `python test_ollama.py`.
