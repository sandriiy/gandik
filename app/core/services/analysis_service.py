from app.core.clients.openai_client import OpenAIClient

class AnalysisService:
    def __init__(self) -> None:
        self.openai_client = OpenAIClient()

    def pick_best_topic(self, trends: list[dict]) -> str | None:
        analyzed_trends = self.openai_client.analyze_trends(trends)
        if not analyzed_trends:
            return None

        first_item = analyzed_trends[0]

        if isinstance(first_item, dict):
            return first_item.get("name") or first_item.get("text")

        return None