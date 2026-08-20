"""Environment configuration helpers for Stage 02."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv


def load_env(env_path: str | Path | None = None) -> bool:
    """Load environment variables from the homework's local ``.env`` file.

    Parameters
    ----------
    env_path:
        Optional explicit path. When omitted, the helper first checks the
        current directory and then the project root beside ``src``.
    """

    if env_path is None:
        candidates = [Path.cwd() / ".env", Path(__file__).resolve().parents[1] / ".env"]
        env_path = next((path for path in candidates if path.exists()), candidates[-1])
    return load_dotenv(dotenv_path=Path(env_path), override=False)


def get_key(name: str = "API_KEY", default: str | None = None, *, required: bool = False) -> str | None:
    """Return an environment value and optionally require it to be present."""

    value = os.getenv(name, default)
    if required and not value:
        raise KeyError(f"Required environment variable is missing: {name}")
    return value
