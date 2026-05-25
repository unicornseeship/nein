from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Settings:
    dry_run: bool = False
    generate_audio: bool = False
    audio_output_dir: Optional[str] = None


DEFAULT_SETTINGS = Settings()
