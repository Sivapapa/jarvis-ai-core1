"""Shared message contract for typed text and future speech-recognition input."""
from dataclasses import dataclass
from typing import Literal

InputSource = Literal["text", "voice"]


@dataclass(frozen=True)
class UserMessage:
    text: str
    source: InputSource
    language: str = "auto"


def create_user_message(text: str, source: InputSource = "text", language: str = "auto") -> UserMessage:
    """Normalize typed or recognized words into one Jarvis message."""
    if source not in ("text", "voice"):
        raise ValueError("source must be 'text' or 'voice'")
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("message text cannot be empty")
    if language not in ("auto", "en", "ta", "en-ta"):
        raise ValueError("language must be auto, en, ta, or en-ta")
    return UserMessage(text=cleaned, source=source, language=language)
