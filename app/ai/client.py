import requests
from app.core.logger import get_logger

logger = get_logger("ai_client")


class OllamaClient:
    def __init__(self, model="phi"):
        self.base_url = "http://localhost:11434/api/generate"
        self.model = model

    def generate(self, prompt: str) -> str:

        try:
            logger.info("Starting AI generation")

            response = requests.post(
                self.base_url,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False
                },
                timeout=90
            )

            response.raise_for_status()

            data = response.json()
            result = data.get("response", "").strip()

            if not result:
                logger.warning("AI returned empty response")

            logger.info("AI generation successful")

            return result

        except requests.exceptions.Timeout:
            logger.error("AI request timed out")
            return None

        except requests.exceptions.RequestException as e:
            logger.error(f"AI request failed: {e}")
            return None