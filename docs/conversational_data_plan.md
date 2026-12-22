# Jarvis Conversational Dataset v1 — collection and quality plan

## Target behaviour

- Default Tamil replies: common everyday spoken Tamil, broadly understandable across Tamil Nadu.
- Accept Tamil script, Romanised Tanglish, Tamil-script code-mixing, and English.
- Match the user's language naturally; handle mid-message language switches.
- Understand formal Tamil, but do not default to literary/formal replies.
- Friendly and respectful; avoid overusing regional slang or intimate forms such as "da/di".

## Dataset review (23 December 2026)

### Candidate A — Tanglish-Corpus-185k
- URL: https://huggingface.co/datasets/vishnu-n/Tanglish-Corpus-185k
- Dataset card declares CC BY 4.0 and describes 185,973 Roman-script Tanglish sentences.
- Use: candidate for input-language coverage, spelling variation, and code-mix recognition.
- Limitation: raw sentences, not prompt/assistant-response pairs; social-media source mix and domain/demographic bias are documented.
- Decision: inspect and filter a small pilot after preserving attribution and recording the exact dataset revision. Do not treat raw comments as assistant responses.

### Candidate B — Madras-Tamil
- URL: https://huggingface.co/datasets/comfyinsta/Madras-Tamil
- Dataset card declares CC BY 4.0; viewer shows about 50k two-message records and labels it spoken/colloquial Tamil / translation.
- Use: candidate for spoken-Tamil wording and English↔Tamil translation-style examples.
- Limitation: sample records include religious/news-like translation content and some inconsistent or awkward translations; "Madras" label does not guarantee broad everyday Tamil.
- Decision: inspect quality, filter topic/style, and manually review a sample before any training.

### Candidate C — TamilTech-QA
- URL: https://huggingface.co/datasets/dheepakkaran/TamilTech-QA
- Dataset card declares CC BY 4.0; viewer shows about 3.55k training rows with question/answer, Tanglish ratio, language tags and source fields.
- Use: possible narrow technical-help conversation subset.
- Limitation: domain-specific and viewer examples indicate YouTube-derived tech content; it is not general conversation.
- Decision: do not merge into the general assistant corpus without reviewing provenance, quality, attribution and a representative sample.

### Candidate D — Chat2Find-Corpus
- URL: https://huggingface.co/datasets/Chat2Find/Chat2Find-Corpus
- Dataset card declares MIT and about 279k records; examples include Tamil, Sinhala, English and code-mixing.
- Use: not selected for the first India-Tamil conversational pilot.
- Limitation: platform-derived data and Sri Lankan context/variety; examples are often formal or task-heavy rather than casual Tamil Nadu chat.
- Decision: exclude from v1 unless provenance, permissions, privacy and dialect suitability are independently verified.

## Data governance rules

1. Never scrape private chats, personal messages, or user accounts.
2. Never assume a dataset's license covers every underlying source; inspect its card, provenance and terms.
3. Keep original source, revision/commit, license, attribution, and transformation details with each imported record.
4. Remove personal data, handles, phone numbers, addresses, and other identifiers before use.
5. Deduplicate exact and near-duplicate text; filter spam, abusive content, and low-quality machine translations.
6. Keep train/validation/test splits separate by conversation/source where possible to reduce leakage.
7. Maintain a human-reviewed evaluation set that is not used for training.
8. Do not train on raw social-media text as assistant answers. It can help recognise input forms, but response behaviour needs curated dialogue or instruction-response pairs.
9. Do not use audio datasets for voice training until their access terms and consent conditions are checked.

## Recommended v1 composition

- General conversational instruction/response pairs in common everyday Tamil.
- Tanglish question → natural Tanglish answer pairs.
- Tamil-script code-mix question → natural code-mix answer pairs.
- English question → clear English answer pairs.
- Parallel intent examples across all three styles to teach equivalent meaning.
- A smaller set of formal-Tamil inputs with casual-Tamil replies to teach comprehension without copying formal style.

Start with a carefully reviewed pilot, not a large blind download. Report dataset counts, filters, source proportions and license notes before training.

## Evaluation criteria

- Intent preservation across Tamil script, Roman Tanglish and English.
- Naturalness judged by native Tamil speakers from different regions.
- Avoid overly literary vocabulary and forced slang.
- Appropriate respectful register; no automatic "da/di".
- Correct code-switching and named entities.
- Consistent answers across equivalent prompts.
