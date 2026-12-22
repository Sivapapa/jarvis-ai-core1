# Jarvis language target: English with Indian accent support

## Product decision

Jarvis v1 focuses on **English only**. It should understand and communicate in clear, natural English, with strong support for Indian English speech and usage.

The goal is not to imitate or exaggerate an accent. Jarvis should robustly understand English spoken by people across India, including variation in:
- pronunciation of consonants and vowels
- syllable timing, stress, rhythm and intonation
- speaking speed, pauses and connected speech
- Indian names, places, institutions and common English vocabulary
- common Indian-English phrasing and code-switching into English technical terms

Jarvis should reply in clear, natural English by default. It should not force an American or British style, and it should not stereotype speakers based on accent.

## Architecture distinction

Accent understanding is primarily an audio/speech-recognition challenge, not something that can be solved by text-only language-model training.

Build and evaluate two connected capabilities:
1. **Speech input (ASR):** transcribe Indian-accented English reliably from microphone audio, across speakers, devices and realistic noise conditions.
2. **English language model:** understand the transcript, follow instructions, reason and generate clear English responses.

Keep speech recognition evaluation separate from text-model evaluation. Later voice output (TTS) is a separate component and is not required for the current text-first milestone.

## Existing pilot status

The existing English + Tamil corpus, tokenizer and 500-step checkpoint are historical pipeline experiments. They are not an English-only assistant and do not establish Indian-accent speech recognition. Preserve the checkpoint as a baseline; do not overwrite it.

## Data policy

- Prioritise licensed, consented English text and Indian English speech/audio datasets with clear provenance and terms.
- Verify dataset cards, licences, speaker consent, permitted use, source revision and redistribution restrictions before downloading or training.
- Do not scrape private conversations or collect recordings without informed consent.
- Do not infer a speaker's identity, region, caste, religion or other personal traits from accent.
- Include diversity across Indian English speakers, regions, genders, ages and recording conditions only where the dataset's consent and licence permit it.
- Keep audio, transcripts and metadata securely; remove personal identifiers where possible.
- Maintain speaker-separated train, validation and test splits to avoid leakage.
- Build a human-reviewed evaluation set of Indian-accented English speech with accurate transcripts.

## Evaluation

Measure:
- word error rate (WER) and character error rate (CER) for speech recognition
- performance across different Indian English speakers and recording conditions
- named-entity accuracy for Indian names and places
- instruction following and factual accuracy for the English model
- response clarity and naturalness

Do not claim strong Indian-accent understanding until held-out speech tests support it.
