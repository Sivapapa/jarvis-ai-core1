"""Speech-recognition integration boundary. No microphone or ASR model is included yet."""
from pathlib import Path
from typing import Protocol


class SpeechRecognizer(Protocol):
    def transcribe(self, audio_path: str | Path, language: str = "auto") -> str:
        """Return recognized English, Tamil, or mixed-language words as text."""
        ...


def transcribe_to_text(audio_path: str | Path, recognizer: SpeechRecognizer, language: str = "auto") -> str:
    """Convert an audio file to text using an injected recognizer."""
    path = Path(audio_path)
    if not path.is_file():
        raise FileNotFoundError(f"Audio file not found: {path}")
    if language not in ("auto", "en", "ta", "en-ta"):
        raise ValueError("language must be auto, en, ta, or en-ta")
    text = recognizer.transcribe(path, language=language)
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Speech recognizer returned no usable text")
    return text.strip()
