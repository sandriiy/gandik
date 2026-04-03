from datetime import datetime, timedelta, timezone
from typing import Any

import httpx

from app.config.settings import settings
from app.core.creds.token_store import FileTokenStore

class XTokenService:
    TOKEN_URL = "https://api.x.com/2/oauth2/token"

    def __init__(self) -> None:
        self.token_store = FileTokenStore(settings.x_token_file)

    def bootstrap_from_settings(self) -> None:
        stored_tokens = self.token_store.load_tokens()
        if stored_tokens:
            return

        if settings.x_access_token or settings.x_refresh_token:
            expires_at = None
            if settings.x_access_token:
                expires_at = (
                    datetime.now(timezone.utc) + timedelta(minutes=110)
                ).isoformat()

            self.token_store.save_tokens(
                {
                    "access_token": settings.x_access_token,
                    "refresh_token": settings.x_refresh_token,
                    "token_type": settings.x_token_type,
                    "scope": settings.x_scopes,
                    "expires_at": expires_at,
                }
            )

    def load_tokens(self) -> dict[str, Any]:
        self.bootstrap_from_settings()
        return self.token_store.load_tokens()

    def get_valid_access_token(self) -> str:
        tokens = self.load_tokens()
        access_token = tokens.get("access_token")
        refresh_token = tokens.get("refresh_token")
        expires_at = tokens.get("expires_at")

        if access_token and not self._is_expired_or_missing(expires_at):
            return access_token

        if not refresh_token:
            raise RuntimeError("Missing X refresh token")

        refreshed_tokens = self.refresh_access_token(refresh_token)

        merged_tokens = {
            **tokens,
            **refreshed_tokens,
        }

        expires_in = refreshed_tokens.get("expires_in")
        if expires_in:
            merged_tokens["expires_at"] = (
                datetime.now(timezone.utc) + timedelta(seconds=int(expires_in) - 60)
            ).isoformat()

        self.token_store.save_tokens(merged_tokens)

        new_access_token = merged_tokens.get("access_token")
        if not new_access_token:
            raise RuntimeError("Failed to obtain X access token")

        return new_access_token

    def refresh_access_token(self, refresh_token: str) -> dict[str, Any]:
        data = {
            "refresh_token": refresh_token,
            "grant_type": "refresh_token",
            "client_id": settings.x_client_id,
        }

        response = httpx.post(
            self.TOKEN_URL,
            headers={
                "Content-Type": "application/x-www-form-urlencoded",
            },
            data=data,
            auth=(settings.x_client_id, settings.x_client_secret),
            timeout=30.0,
        )
        response.raise_for_status()
        return response.json()

    @staticmethod
    def _is_expired_or_missing(expires_at: str | None) -> bool:
        if not expires_at:
            return True

        try:
            expires_dt = datetime.fromisoformat(expires_at)
        except ValueError:
            return True

        if expires_dt.tzinfo is None:
            expires_dt = expires_dt.replace(tzinfo=timezone.utc)

        return datetime.now(timezone.utc) >= expires_dt