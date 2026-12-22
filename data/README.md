# English + Tamil text training data

Jarvis's first language milestone is written English and Tamil. Tamil must be represented in Tamil script (தமிழ்), including natural sentences, punctuation, everyday expressions, and English-Tamil code-switching where source permissions allow it.

## Text and voice input plan

Jarvis is intended to accept both typed messages and spoken commands in English and Tamil. For the first implementation stage, prepare text data for the language model and tokenizer. Spoken commands will later be transcribed by a separate speech-recognition component and passed into the same AI conversation path. Jarvis will display text replies; speech output is deferred.

Do not collect or train on audio in this text-corpus stage. Audio and ASR data will be reviewed separately when the speech-recognition milestone begins.

## Before adding any data

1. Use text you created, public-domain text, or material whose license clearly permits the intended machine-learning training and later use.
2. Record the exact source, creator or publisher, URL or source identifier, license, retrieval date, language, and restrictions in manifest.csv.
3. Do not assume that content being publicly readable online means it is licensed for model training.
4. Do not add private chats, personal records, credentials, copyrighted books, scraped social posts, or user data without appropriate rights and consent.
5. Keep source files and model datasets out of Git. The repository should contain code and documentation, not the corpus itself.

## Corpus layout

For the first controlled experiment, prepare one UTF-8 file at data/train.txt. It may contain multiple documents separated by blank lines. Preserve Tamil Unicode text; do not transliterate Tamil into Latin letters.

Aim for balanced, diverse English and Tamil material. Track actual language proportions rather than assuming the corpus is balanced. Include clean prose, explanations, dialogue, instructions, and everyday language only where the source license allows it. Keep a separate held-out validation file later; do not evaluate on training text alone.

## Dataset manifest

Copy manifest.example.csv to manifest.csv and fill one row per source before incorporating it. Never invent a license or leave an unclear source marked as approved.

## Current status

No real corpus is included yet. The tokenizer script intentionally stops if the corpus is missing, too small, or does not contain both Tamil and English. Do not start tokenizer or model training until the sources and permissions are checked.
