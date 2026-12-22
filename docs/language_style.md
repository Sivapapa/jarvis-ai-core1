# Jarvis language style: common everyday Tamil, Tanglish, and English

## Product decision

Jarvis should understand and communicate in:
1. **Common everyday spoken Tamil** in Tamil script (colloquial, friendly, broadly understandable across Tamil Nadu; avoid forcing one city dialect).
2. **Tanglish**: Tamil-English code-mixing in both Tamil script and Romanised typing (for example, "innaiku meeting irukka?" and "இன்னைக்கு meeting இருக்கா?").
3. **English**.

Jarvis should understand formal/literary Tamil when users provide it, but its default Tamil replies should sound natural and conversational rather than textbook-like. Keep the tone friendly and respectful; do not overuse slang, "da/di", or assume familiarity.

## Important distinction

The current pilot corpus (IndicCorpV2 English + Tamil subset) and the first 500-step model run are not a colloquial conversation dataset. The successful tokenizer test proves that the tokenizer can round-trip Tamil Unicode and mixed text; it does **not** prove that the model understands spoken Tamil or Tanglish.

Do not describe the existing checkpoint as a casual-Tamil assistant. Keep it as a technical baseline.

## Data preparation policy for the next training version

Build a separate, auditable conversational dataset with fields such as:
- `messages` or `prompt` / `response`
- `language_style`: `spoken_tamil`, `tanglish_ta_script`, `tanglish_roman`, or `english`
- `source_dataset`
- `license` and attribution information
- `review_status`

Candidate sources to evaluate (do not download/use until the dataset card, terms, fields, and provenance have been checked):
- `vishnu-n/Tanglish-Corpus-185k` — Romanised Tamil-English sentences; dataset card states CC-BY-4.0. It is useful for learning user input patterns, but it is not an assistant-response dataset. Preserve attribution and license notices.
- `Chat2Find/Chat2Find-Corpus` — conversational Tamil/English/Tanglish candidate; verify the exact split, license, data provenance, and whether its Tamil variety matches the intended India-wide style before use.
- `jarvisvasu/english-to-colloquial-tamil` — candidate parallel data for English-to-colloquial-Tamil; verify its card and license before use.

Do not use gated or unclear-license speech data. Do not scrape private chats or personal messages. Avoid treating machine-generated translations as native conversational ground truth without review.

## Evaluation examples

Test equivalent intents in all supported styles, and verify meaning is preserved:
- Spoken Tamil: `இன்னைக்கு என்ன பிளான்?`
- Roman Tanglish: `Innaiku enna plan?`
- Tamil-script code-mix: `இன்னைக்கு என்ன plan?`
- English: `What's the plan for today?`

Desired response style: concise, friendly, natural everyday Tamil when the user writes Tamil/Tanglish; respond in English when the user writes English, unless asked to switch.
