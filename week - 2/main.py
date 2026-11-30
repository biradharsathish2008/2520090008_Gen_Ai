"""Interactive command-line application for Gemini and Ollama."""

import os

from dotenv import load_dotenv

from llm_client import GeminiProvider, LLMClient, OllamaProvider


def choose_provider() -> LLMClient | None:
    """Ask the user which provider to use and return its shared client."""
    while True:
        print("\nChoose a provider:")
        print("1. Gemini")
        print("2. Ollama (Llama 3.2)")
        choice = input("Enter 1 or 2: ").strip()

        if choice == "1":
            api_key = os.getenv("GEMINI_API_KEY", "").strip()
            if not api_key or api_key == "your_gemini_api_key_here":
                print(
                    "Gemini API key is missing. Copy .env.example to .env and set GEMINI_API_KEY."
                )
                return None
            model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()
            try:
                return LLMClient(GeminiProvider(api_key, model_name))
            except (ValueError, RuntimeError) as exc:
                print(f"Could not start Gemini: {exc}")
                return None
        if choice == "2":
            return LLMClient(OllamaProvider(model_name="llama3.2"))
        print("Invalid choice. Please enter 1 or 2.")


def main() -> None:
    load_dotenv()
    print("Welcome to the Provider-Agnostic LLM Client!")
    client = choose_provider()
    if client is None:
        return

    print("\nAsk a question. Type 'exit' to quit.")
    while True:
        prompt = input("\nYou: ").strip()
        if prompt.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        if not prompt:
            print("Please enter a question before submitting.")
            continue
        try:
            answer = client.generate(prompt)
            print(f"\nAssistant: {answer}")
        except RuntimeError as exc:
            print(f"\nError: {exc}")


if __name__ == "__main__":
    main()
