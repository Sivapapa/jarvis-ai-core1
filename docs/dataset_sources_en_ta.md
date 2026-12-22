# Candidate dataset sources for Jarvis (English + Tamil)

This is a source-review record, not a claim that the data has already been downloaded or added to the training corpus. Re-check the source page and license before each release or use.

## Text pretraining candidate: AI4Bharat IndicCorpV2

- Source: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
- Dataset card describes it as pretraining data for the IndicCorpV2 research work and states CC0 for datasets created as part of that work.
- The repository contains many language subsets and is very large (the page currently reports about 275 GB overall).
- Plan: investigate only the English and Tamil subsets and use streaming or a carefully limited sample for free Colab experiments. Do not download the full multilingual dataset.
- Preserve the dataset card, citation, subset identifiers, retrieval date, and any conditions in the local manifest.

Important distinction: the older IndicCorp page at https://indicnlp.ai4bharat.org/corpora/ lists CC BY-NC 4.0. Do not confuse that older corpus with IndicCorpV2 or silently transfer one license to the other.

## Tamil speech candidate: Mozilla Common Voice Tamil

- Source: https://mozilladatacollective.com/datasets/cmxnvx9ma00cr06mnmt6qopxz
- The current page identifies it as Tamil scripted speech for ASR and lists CC0-1.0.
- The page currently reports 8.58 GB and 247,748 clips (425.48 hours, including 233.98 validated hours).
- Restrictions: do not identify speakers, clone or imitate their voices, or re-host/re-share the dataset.
- Plan: later use a manageable training/evaluation subset for Tamil speech recognition. Scripted read speech alone will not cover all spontaneous conversational Tamil, accents, noise, or code-switching.

## What this means for Jarvis

1. The text corpus trains the language model/tokenizer to process written English and Tamil.
2. The speech corpus is for a separate speech-recognition component that converts spoken Tamil audio into text.
3. We must evaluate conversational Tamil separately, including natural speaking speed, regional variation, background noise, and Tamil-English code-switching.
4. No source data has been downloaded into this repository. Keep datasets outside Git and use only documented, permitted sources.
