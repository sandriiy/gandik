import httpx

from app.core.creds.x_token_service import XTokenService


class XClient:
    BASE_URL = "https://api.x.com/2"

    def __init__(self) -> None:
        self.token_service = XTokenService()

    def get_trends(self) -> list[dict]:
        return []

    def search_posts(self, query: str) -> list[dict]:
        access_token = self.token_service.get_valid_access_token()

        response = httpx.get(
            f"{self.BASE_URL}/tweets/search/recent",
            headers={
                "Authorization": f"Bearer {access_token}",
            },
            params={
                "query": query,
                "max_results": 10,
            },
            timeout=30.0,
        )
        response.raise_for_status()

        payload = response.json()
        return payload.get("data", [])

    def create_post(self, text: str) -> dict:
        access_token = self.token_service.get_valid_access_token()

        response = httpx.post(
            f"{self.BASE_URL}/tweets",
            headers={
                "Authorization": f"Bearer {access_token}",
                "Content-Type": "application/json",
            },
            json={
                "text": text,
            },
            timeout=30.0,
        )
        response.raise_for_status()
        return response.json()

    def reply_to_post(self, post_id: str, text: str) -> dict:
        access_token = self.token_service.get_valid_access_token()

        response = httpx.post(
            f"{self.BASE_URL}/tweets",
            headers={
                "Authorization": f"Bearer {access_token}",
                "Content-Type": "application/json",
            },
            json={
                "text": text,
                "reply": {
                    "in_reply_to_tweet_id": post_id,
                },
            },
            timeout=30.0,
        )
        response.raise_for_status()
        return response.json()