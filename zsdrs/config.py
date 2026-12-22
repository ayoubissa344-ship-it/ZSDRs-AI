import os
from dataclasses import dataclass


@dataclass
class Config:
    api_key: str = ""
    base_url: str = "http://localhost:11434/v1"
    models: tuple = ()
    timeout: int = 90
    max_tokens: int = 900
    temperature: float = 0.0

    @classmethod
    def from_env(cls):
        env = os.getenv
        return cls(
            api_key=env("ZSDRS_API_KEY", ""),
            base_url=env("ZSDRS_BASE_URL", cls.base_url).rstrip("/"),
            models=tuple(m.strip() for m in env("ZSDRS_MODELS", "").split(",") if m.strip()),
            timeout=int(env("ZSDRS_TIMEOUT", "90")),
            max_tokens=int(env("ZSDRS_MAX_TOKENS", "900")),
            temperature=float(env("ZSDRS_TEMPERATURE", "0")),
        )
