import os
from pathlib import Path

_ENV_PATH = Path(__file__).with_name(".env")


def _load_token() -> str:
    token = os.getenv("BOT_TOKEN")
    if token:
        return token.strip()

    if _ENV_PATH.exists():
        for line in _ENV_PATH.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if not line.startswith("BOT_TOKEN="):
                continue

            value = line.split("=", 1)[1].strip()
            if value and value[0] == value[-1] and value[0] in {"'", '"'}:
                value = value[1:-1]
            return value

    raise RuntimeError(
        "Bot token not found. Set BOT_TOKEN env var or update .env file."
    )


TOKEN = _load_token()