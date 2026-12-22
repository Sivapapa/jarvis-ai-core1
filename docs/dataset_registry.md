# Jarvis v1 dataset registry (English only)

This registry records candidates, not automatic approval to train. Verify exact revision, licence, provenance, access conditions, transcript quality and split policy before using any data.

## Indian-accented English speech (ASR)

| Dataset | Decision | Evidence and constraints |
|---|---|---|
| [Common Voice Indian Accent subset (community mirror)](https://huggingface.co/datasets/ishands/commonvoice-indian_accent) | **Small training-pilot candidate; pending audit** | Dataset card reports 110,088 recordings, 163.89 hours, English (Indian Accent), derived from Mozilla Common Voice v21, and CC0. It is a third-party mirror, not the official Mozilla distribution. Verify exact source version, accent-label provenance, speaker split, audio/transcript quality and that the mirror's contents match Common Voice terms before use. Stream a tiny sample first; do not download all 4.12 GB yet. |
| [AI4Bharat/Svarah](https://huggingface.co/datasets/ai4bharat/Svarah) | **Evaluation candidate only; gated** | Card describes 9.6 hours of transcribed English from 117 speakers across 65 districts in 19 Indian states, including read and spontaneous speech; card states CC BY 4.0. Hugging Face requires authentication and acceptance of access conditions. Keep it held out for evaluation; never train on the evaluation split. |
| [AI4Bharat/NPTEL2020 Indian-English Speech](https://github.com/AI4Bharat/NPTEL2020-Indian-English-Speech-Dataset) | **Research-only candidate; not approved** | Repository describes English educational videos with South-Asian-accented speech, Creative Commons source videos, and subtitle-derived transcripts. It reports about 15,700 hours and 1.1 TB compressed; transcript quality is not manually verified by the dataset authors. Too large for the initial ₹0 pilot; provenance and per-video licence/quality need auditing. |
| [AI4Bharat/IndicVoices](https://huggingface.co/datasets/ai4bharat/IndicVoices) | **Not suitable for English-only ASR** | Current dataset card lists 22 Indian-language configurations and no English configuration. Although the dataset is CC BY 4.0 and has 11,200 hours transcribed across its languages, it is not an English-accent speech source. Do not use for Jarvis English v1. |

### ASR acceptance checklist

- Confirm every selected item is English speech paired with an accurate English transcript.
- Inspect audio duration, sample rate, transcript and accent-label provenance.
- Verify current licence, access conditions, consent/provenance and permitted model-training use.
- Preserve dataset revision, source identifiers, licence and attribution in a manifest.
- Split by speaker before training; keep held-out evaluation speakers completely separate.
- Evaluate WER, CER, Indian names/places and varied recording conditions.
- Do not infer sensitive traits or identity from accent.

## English text / instruction data

| Dataset | Decision | Evidence and constraints |
|---|---|---|
| [Open-Orca/SlimOrca](https://huggingface.co/datasets/Open-Orca/SlimOrca) | **Possible later instruction-tuning candidate only** | Dataset card labels it English and MIT, with about 518K rows. It consists of GPT-4-generated completions; inspect provenance, quality, duplication, safety and applicable upstream terms before use. It is not broad base-pretraining data. |

## Data handling rules

- English only for Jarvis v1. Previously previewed Tamil/Tanglish datasets are out of scope.
- Do not scrape private conversations or collect recordings without informed consent.
- Do not commit raw audio, private transcripts, access tokens or model checkpoints to Git.
- Maintain a manifest with dataset ID, revision, split, licence, attribution, sample count, filtering steps and checksums.
- Keep evaluation data separate from training and tuning.
- No dataset in this registry has been added to the training corpus by this document.
