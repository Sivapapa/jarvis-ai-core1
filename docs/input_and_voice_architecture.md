# Jarvis input architecture: text now, voice integration next

## User-facing requirement

Jarvis is intended to accept both typed English and Tamil messages and spoken English and Tamil commands. For the initial experience, Jarvis displays replies as text. Spoken replies are deferred.

## One shared AI input path

1. The text UI receives typed text, or a future speech-recognition component receives microphone audio.
2. The speech component transcribes audio into text while preserving Tamil script and English-Tamil code-switching.
3. jarvis.input.create_user_message() creates a common UserMessage.
4. The same tokenizer, language model, conversation logic, and text display handle both sources.

The source field records whether words were typed or transcribed from voice. The language field can be auto, en, ta, or en-ta.

## What is implemented

- jarvis/input.py: validated shared message format for typed text and recognized speech.
- jarvis/voice.py: recognizer protocol and audio-file-to-text adapter boundary.
- tests/test_input.py: tests for English text, Tamil voice transcription, validation, and adapter contract.

## What is not implemented yet

- Live microphone capture on Windows or Android.
- A trained English/Tamil speech-recognition model.
- Streaming transcription, wake-word detection, or noise handling.
- A complete chat inference server or Android/Windows user interface.

The voice adapter intentionally has no hosted speech API dependency. A future independent ASR model can implement the SpeechRecognizer protocol. Until then, the voice route is an integration point, not a working microphone feature.

## Platform plan

- Windows: microphone permission, local audio capture, ASR adapter, shared message contract.
- Android: microphone permission, Android audio capture, ASR adapter, shared message contract.
- Both platforms send recognized text through the same Jarvis conversation interface.
- All replies remain visible as text until speech output is deliberately added later.

## Safety and privacy

Microphone capture must be user-initiated and visibly indicated. Provide a stop control, do not record continuously by default, and do not save raw audio unless the user explicitly enables it. Never use speech recordings to identify speakers or imitate voices.
