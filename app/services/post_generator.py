import os
import requests
from dotenv import load_dotenv

load_dotenv()


class PostGenerator:
    def __init__(self):
        self.provider = os.getenv("LLM_PROVIDER", "openai").lower()
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.openai_model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    def generate(self, prompt: str) -> str:
        if self.provider == "openai":
            return self._generate_openai(prompt)

        raise ValueError(f"Unsupported LLM_PROVIDER: {self.provider}")

    def _generate_openai(self, prompt: str) -> str:
        if not self.openai_api_key:
            raise ValueError("OPENAI_API_KEY is missing in .env")

        system_prompt = (
            "Write a short Instagram wisdom post. "
            "Keep it concise, strong, readable, and serious. "
            "No emojis. No hashtags. 2 to 4 short lines maximum."
        )

        response = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {self.openai_api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": self.openai_model,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt},
                ],
                "temperature": 0.8,
            },
            timeout=60,
        )

        response.raise_for_status()
        data = response.json()

        return data["choices"][0]["message"]["content"].strip()