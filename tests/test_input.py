import tempfile
import unittest
from pathlib import Path

from jarvis.input import create_user_message
from jarvis.voice import transcribe_to_text


class InputTests(unittest.TestCase):
    def test_typed_english_message(self):
        message = create_user_message("  Hello Jarvis  ", source="text", language="en")
        self.assertEqual(message.text, "Hello Jarvis")
        self.assertEqual(message.source, "text")

    def test_tamil_voice_transcription_uses_same_message_contract(self):
        message = create_user_message("நாளைக்கு காலை 7 மணிக்கு எழுப்பு", source="voice", language="ta")
        self.assertEqual(message.text, "நாளைக்கு காலை 7 மணிக்கு எழுப்பு")
        self.assertEqual(message.source, "voice")

    def test_empty_message_is_rejected(self):
        with self.assertRaises(ValueError):
            create_user_message("   ")

    def test_unknown_language_is_rejected(self):
        with self.assertRaises(ValueError):
            create_user_message("hello", language="fr")

    def test_voice_adapter_accepts_recognizer(self):
        class FakeRecognizer:
            def transcribe(self, audio_path, language="auto"):
                return "வணக்கம் Jarvis"

        with tempfile.TemporaryDirectory() as directory:
            audio = Path(directory) / "sample.wav"
            audio.write_bytes(b"test")
            text = transcribe_to_text(audio, FakeRecognizer(), language="ta")
            self.assertEqual(text, "வணக்கம் Jarvis")

    def test_missing_audio_is_rejected(self):
        class FakeRecognizer:
            def transcribe(self, audio_path, language="auto"):
                return "hello"

        with self.assertRaises(FileNotFoundError):
            transcribe_to_text("missing-jarvis-audio.wav", FakeRecognizer())


if __name__ == "__main__":
    unittest.main()
