# Jarvis v1 dataset registry (English only)

This registry records candidates, not an approval to train. Do not download or train on a candidate until its exact revision, licence, provenance, access conditions, transcript quality and split policy have been reviewed.

## Indian-accented English speech (ASR)

| Dataset | Current decision | Evidence and constraints |
|---|---|---|
| [AI4Bharat/Svarah](https://huggingface.co/datasets/ai4bharat/Svarah) | **Evaluation candidate only** | Dataset card describes 9.6 hours of transcribed English from 117 speakers across 65 districts in 19 Indian states, including read and spontaneous speech. Card states CC BY 4.0. Hugging Face access requires accepting the dataset conditions. Keep its test split held out; do not train on it. |
| [AI4Bharat/IndicVoices](https://huggingface.co/datasets/ai4bharat/IndicVoices) | **Investigate as a possible training source; not approved yet** | Card describes 23.7K hours across 22 Indian languages, 51K speakers and 400+ districts, with 11.2K hours transcribed (update dated 2025-12-23). Card states CC BY 4.0 and access requires accepting conditions. The English-specific configuration, transcript availability, exact audio delivery and suitability for English-only ASR still need verification. Do not assume all 23.7K hours are English or fully transcribed. |

### ASR acceptance checklist

- Confirm the selected subset is English speech, not speech-translation pairs or non-English speech.
- Inspect several audio/transcript pairs and audio duration/sample-rate metadata.
- Verify current licence, access conditions, consent/provenance and permitted model-training use.
- Preserve dataset revision, source identifiers, licence and attribution in a manifest.
- Split by speaker before training; never let the evaluation speakers leak into training.
- Evaluate word error rate (WER), character error rate (CER), named entities and performance under varied recording conditions.
- Do not infer sensitive traits or identity from accent.

## English text / instruction data

| Dataset | Current decision | Evidence and constraints |
|---|---|---|
| [Open-Orca/SlimOrca](https://huggingface.co/datasets/Open-Orca/SlimOrca) | **Possible later instruction-tuning candidate only** | Dataset card identifies English text, about 518K conversation rows and MIT licence. It is a curated set of model-generated completions; inspect provenance, quality, duplication, safety and task mix before use. It is not a substitute for broad language-model pretraining data. |

## Data handling rules

- English only for Jarvis v1. Previously previewed Tamil/Tanglish datasets are out of scope.
- Do not scrape private conversations or collect recordings without informed consent.
- Do not commit raw audio, private transcripts, access tokens or model checkpoints to Git.
- Store a reproducible manifest with dataset ID, revision, split, licence, attribution, sample count, filtering steps and checksums.
- Keep evaluation data separate from all training and tuning.
- No dataset in this registry has been downloaded into the training corpus by this document.
