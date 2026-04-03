from app.core.clients.openai_client import OpenAIClient
from app.core.clients.x_client import XClient

class PostService:
    def __init__(self) -> None:
        self.openai_client = OpenAIClient()
        self.x_client = XClient()

    def create_and_publish_post(self, topic: str) -> dict:
        text = self.openai_client.generate_post(topic)
        return self.x_client.create_post(text)