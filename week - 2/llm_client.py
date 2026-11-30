"""Provider implementations and the shared LLM client interface."""

from abc import ABC, abstractmethod

import requests


class LLMProvider(ABC):
    """Base class for language model providers."""

    @abstractmethod
    def generate(self, prompt: str) -> str:
        """Generate text from a prompt."""


class GeminiProvider(LLMProvider):
    """Generate text using Google's Gemini API."""

    def __init__(self, api_key: str, model_name: str = "gemini-2.5-flash") -> None:
        if not api_key:
            raise ValueError("Gemini API key is required. Set GEMINI_API_KEY in your .env file.")
        try:
            from google import genai
        except ImportError as exc:
            raise RuntimeError(
                "The google-genai package is missing. Install dependencies with: pip install -r requirements.txt"
            ) from exc

        self._client = genai.Client(api_key=api_key)
        self.model_name = model_name

    def generate(self, prompt: str) -> str:
        try:
            response = self._client.models.generate_content(
                model=self.model_name,
                contents=prompt,
            )
            if not response.text:
                raise RuntimeError("Gemini returned an empty response.")
            return response.text
        except Exception as exc:
            # Avoid including request configuration or credentials in the error.
            raise RuntimeError(f"Gemini request failed: {exc}") from None


class OllamaProvider(LLMProvider):
    """Generate text using a locally running Ollama server."""

    def __init__(
        self,
        model_name: str = "llama3.2",
        endpoint: str = "http://localhost:11434/api/generate",
        timeout: int = 120,
    ) -> None:
        self.model_name = model_name
        self.endpoint = endpoint
        self.timeout = timeout

    def generate(self, prompt: str) -> str:
        try:
            response = requests.post(
                self.endpoint,
                json={"model": self.model_name, "prompt": prompt, "stream": False},
                timeout=self.timeout,
            )
        except requests.ConnectionError as exc:
            raise RuntimeError(
                "Could not connect to Ollama. Make sure Ollama is installed and running."
            ) from exc
        except requests.Timeout as exc:
            raise RuntimeError("Ollama took too long to respond. Please try again.") from exc
        except requests.RequestException as exc:
            raise RuntimeError(f"Ollama request failed: {exc}") from exc

        if response.status_code == 404:
            raise RuntimeError(
                f"Ollama could not find model '{self.model_name}'. Download it with: ollama pull {self.model_name}"
            )
        try:
            response.raise_for_status()
            result = response.json()
        except requests.RequestException as exc:
            raise RuntimeError(f"Ollama returned an error: {exc}") from exc
        except ValueError as exc:
            raise RuntimeError("Ollama returned an unreadable response.") from exc

        if "error" in result:
            message = str(result["error"])
            if "model" in message.lower() and "not found" in message.lower():
                raise RuntimeError(
                    f"Ollama could not find model '{self.model_name}'. Download it with: ollama pull {self.model_name}"
                )
            raise RuntimeError(f"Ollama error: {message}")
        if "response" not in result:
            raise RuntimeError("Ollama response did not contain generated text.")
        return result["response"]


class LLMClient:
    """Shared interface that delegates generation to the selected provider."""

    def __init__(self, provider: LLMProvider) -> None:
        self.provider = provider

    def generate(self, prompt: str) -> str:
        return self.provider.generate(prompt)
