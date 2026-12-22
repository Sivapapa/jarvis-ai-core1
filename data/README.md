# English + Tamil training data

Jarvis starts with **English and Tamil**. Tamil must be represented in Tamil script (தமிழ்) as well as natural written usage, including punctuation and common code-switching between English and Tamil.

## Important distinction: text vs live speech

This folder is for text used to train the language model and tokenizer. It does **not** teach Jarvis to hear live Tamil speech. Live speech understanding needs a separate speech-recognition (ASR) component trained or evaluated on properly licensed Tamil audio and transcripts. We will build that as a separate stage.

## Before adding any data

1. Use text you created, public-domain text, or material whose license clearly permits the intended machine-learning training and later use.
2. Record the exact source, creator/publisher, URL or source identifier, license, retrieval date, language, and any restrictions in `manifest.csv`.
3. Do not assume that content being publicly readable online means it is licensed for model training.
4. Do not add private chats, personal records, credentials, copyrighted books, scraped social posts, or user data without appropriate rights and consent.
5. Keep source files and model datasets out of Git. The repository should contain code and documentation, not the corpus itself.

## Corpus layout

For the first controlled experiment, prepare one UTF-8 file at `data/train.txt`. It may contain multiple documents separated by blank lines. Preserve Tamil Unicode text; do not transliterate Tamil into Latin letters.

Aim for balanced, diverse English and Tamil material. Track actual language proportions rather than assuming the corpus is balanced. Include clean prose, explanations, dialogue, instructions, and everyday language only where the source license allows it. Keep a separate held-out validation file later; do not evaluate on training text alone.

## Dataset manifest

Copy `manifest.example.csv` to `manifest.csv` and fill one row per source before incorporating it. Never invent a license or leave an unclear source marked as approved.

## Current status

No real corpus is included yet. The tokenizer script intentionally stops if the corpus is missing, too small, or does not contain both Tamil and English. Do not start tokenizer or model training until the sources and permissions are checked.
