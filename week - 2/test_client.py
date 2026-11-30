"""Unit tests for the provider-agnostic client."""

import unittest

from llm_client import LLMClient


class FakeProvider:
    """A predictable provider used to test the client without network access."""

    def __init__(self) -> None:
        self.received_prompt = None

    def generate(self, prompt: str) -> str:
        self.received_prompt = prompt
        return "AI stands for Artificial Intelligence."


class TestLLMClient(unittest.TestCase):
    def setUp(self) -> None:
        self.provider = FakeProvider()
        self.client = LLMClient(self.provider)

    def test_returns_provider_response(self) -> None:
        result = self.client.generate("What does AI stand for?")
        self.assertEqual(result, "AI stands for Artificial Intelligence.")

    def test_forwards_prompt_to_provider(self) -> None:
        prompt = "Explain machine learning simply."
        self.client.generate(prompt)
        self.assertEqual(self.provider.received_prompt, prompt)


if __name__ == "__main__":
    unittest.main()
