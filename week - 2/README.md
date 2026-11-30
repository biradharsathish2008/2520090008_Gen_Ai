# Week-2 Project: Provider-Agnostic LLM Client

## Project objective

This command-line project sends questions to either Google's Gemini service or a local Ollama model. Both providers are used through the same `LLMClient` interface.

## What provider-agnostic means

Provider-agnostic means the rest of the application can use one common interface without depending on the details of a particular AI service. The provider can be changed while calls to `LLMClient.generate()` stay the same.

## Technologies used

- Python
- Google `google-genai` library
- Requests for the Ollama HTTP API
- `python-dotenv` for local environment settings
- `unittest` and pytest for tests

## Project structure

```text
week-2/
├── llm_client.py
├── main.py
├── test_client.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## How the providers work

`GeminiProvider` sends a prompt to the Gemini API using `google-genai`. Its model name can be set with `GEMINI_MODEL`.

`OllamaProvider` sends a non-streaming HTTP request to `http://localhost:11434/api/generate` and returns the generated response. It uses the local `llama3.2` model by default.

`LLMClient` accepts a provider and forwards each prompt to it. It does not contain provider-specific API calls.

## Installation on Windows

Open PowerShell in this folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal, then activate the environment again.

## Configure Gemini

Copy the example file to `.env` and edit it:

```powershell
Copy-Item .env.example .env
```

Put your own key in `GEMINI_API_KEY` and select an available model in `GEMINI_MODEL`. Keep `.env` private; it is ignored by Git. Do not put a real key in `.env.example`.

## Install and run Ollama

Install Ollama for Windows from [ollama.com/download](https://ollama.com/download), then open PowerShell and download Llama 3.2:

```powershell
ollama pull llama3.2
```

Make sure Ollama is running locally before selecting it in the application. Ollama's local API is normally available at `http://localhost:11434`.

## Run the application

Activate the virtual environment if needed, then run:

```powershell
python main.py
```

Choose `1` for Gemini or `2` for Ollama, enter questions, and type `exit` to quit.

## Run unit tests

```powershell
python -m pytest test_client.py -v
```

The tests use a fake provider, so they do not need a Gemini key or a running Ollama server.
