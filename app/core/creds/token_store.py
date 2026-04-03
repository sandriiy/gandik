import json
from pathlib import Path
from typing import Any


class FileTokenStore:
    def __init__(self, file_path: str) -> None:
        self.file_path = Path(file_path)

    def load_tokens(self) -> dict[str, Any]:
        if not self.file_path.exists():
            return {}

        content = self.file_path.read_text(encoding="utf-8").strip()
        if not content:
            return {}

        return json.loads(content)

    def save_tokens(self, tokens: dict[str, Any]) -> None:
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        self.file_path.write_text(
            json.dumps(tokens, indent=2),
            encoding="utf-8",
        )

    def clear_tokens(self) -> None:
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        self.file_path.write_text("{}", encoding="utf-8")