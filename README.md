# Jarvis AI Core

An independent AI research and development project.

## Project direction

Jarvis is being developed as an independent AI system, with the long-term goal of building two separately trained models:

- **Jarvis Online:** a larger model intended to run on project-controlled online infrastructure.
- **Jarvis Offline:** a smaller model intended to run locally on Android devices.

The project aims to develop its own tokenizer, model architecture, training pipeline, datasets with documented provenance and licensing, evaluation tools, and inference runtime. It will not rely on ChatGPT, Gemini, or Claude APIs, and the initial models will be trained from random initialization rather than starting from pretrained model weights.

## Language and interaction goal

Jarvis is intended to understand English and Tamil, including natural Tamil script and English-Tamil code-switching. Users should be able to type messages or speak commands. Both input modes will enter one shared conversation pipeline as text. Jarvis will display replies as text; spoken replies are deferred.

The repository now includes a shared message contract and a speech-recognition adapter boundary. Live microphone capture and a trained English/Tamil speech-recognition model are not implemented yet.

## Current stage

This repository is at the foundation stage. No capable assistant model has been trained yet. Early experiments use tiny models to validate the training pipeline; these experiments are not expected to provide general-purpose assistant performance.

## Development principles

1. Build and test each component in small, reproducible steps.
2. Save checkpoints frequently, especially when using temporary free compute.
3. Document dataset sources, permissions, and licensing.
4. Measure model quality instead of claiming capability without evaluation.
5. Keep secrets, private data, datasets, and model checkpoints out of Git.
6. Require visible user permission for microphone capture and consequential device actions.

## Planned components

- English + Tamil tokenizer and text processing
- Shared typed-text and voice-transcription message interface
- Independent speech recognition for English and Tamil
- Transformer model implementation
- Training, checkpointing, evaluation, and generation
- Windows and Android input interfaces
- Separate online and Android-oriented offline development paths

## Compute and cost

The project begins with a zero-budget approach. Free notebook GPUs may be used for small experiments when available, but their availability and usage limits can change. Training a highly capable general-purpose model from scratch requires substantial data, compute, engineering, and funding.

## License

A project license will be added after the intended reuse and distribution terms are decided.
