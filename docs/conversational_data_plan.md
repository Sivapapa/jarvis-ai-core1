# Jarvis English v1 — data and evaluation plan

## Target behaviour

- English only for the current version.
- Understand clear, natural English from text and speech.
- Robustly recognise Indian-accented English across different speakers, pronunciation patterns, speeds and recording conditions.
- Understand common Indian-English phrasing, names, places and technical vocabulary without stereotyping speakers.
- Reply in clear, natural English; do not force an American or British accent/style.

## Architecture

Treat these as connected but separately evaluated components:

1. **Automatic speech recognition (ASR):** microphone audio to English transcript, with Indian-accent robustness.
2. **English language model:** transcript or typed text to understanding, instruction following and response generation.
3. **Text-to-speech (TTS), later:** optional spoken output. The current milestone remains text-first.

A text-only dataset cannot teach a model to recognise accent from audio. ASR needs suitable speech recordings paired with accurate transcripts.

## Review of the previous Tamil/Tanglish candidates

These were inspected only as exploratory candidates. They are now out of scope for Jarvis English v1:
- Tanglish-Corpus-185k: do not use for current training.
- Madras-Tamil: do not use for current training.
- TamilTech-QA: do not use for current training; inspected example showed a question/answer mismatch and noisy video metadata.

No records from these datasets have been added to Jarvis training data.

## Data sourcing requirements

Before selecting English text or Indian English speech datasets, verify:
- exact dataset card and current revision
- licence and commercial/non-commercial restrictions
- source provenance and speaker consent for audio
- whether model training and redistribution are explicitly permitted
- transcript quality, language variety and recording conditions
- privacy risks and personal information in transcripts/metadata

Do not scrape private chats or record people without informed consent. Do not use unclear-license or gated audio datasets. Preserve source, revision, licence, attribution and transformation details.

## Evaluation plan

For ASR:
- report word error rate (WER) and character error rate (CER)
- test on speakers and recordings held out from training
- include varied Indian English pronunciation, pace, microphones and background noise
- measure named-entity accuracy for Indian names and places
- inspect errors by speaker and condition without making identity assumptions

For the English language model:
- evaluate instruction following, comprehension, factuality, helpfulness and clear English responses
- include Indian contexts, names, places, dates, units and common terminology
- keep a human-reviewed held-out evaluation set separate from training

## Current baseline

The earlier English + Tamil pilot and its checkpoint are historical pipeline experiments only. Keep them unchanged as a baseline. Do not describe them as an English assistant or as evidence of Indian-accent speech recognition.

## Next milestone

Select a small number of clearly licensed English text and Indian English speech datasets. Review their licences, consent/provenance and sample quality before downloading or training. Publish a dataset manifest and evaluation plan first.
