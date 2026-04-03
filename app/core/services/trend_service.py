from app.core.clients.x_client import XClient

class TrendService:
    def __init__(self) -> None:
        self.x_client = XClient()

    def fetch_trends(self) -> list[dict]:
        return self.x_client.get_trends()