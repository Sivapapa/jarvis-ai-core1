# Jarvis AI Core

An independent AI research and development project.

## Project direction

Jarvis is being developed as an independent AI system, with the long-term goal of building two separately trained models:

- **Jarvis Online:** a larger model intended to run on project-controlled online infrastructure.
- **Jarvis Offline:** a smaller model intended to run locally on Android devices.

The project aims to develop its own tokenizer, model architecture, training pipeline, datasets with documented provenance and licensing, evaluation tools, and inference runtime. It will not rely on ChatGPT, Gemini, or Claude APIs, and the initial models will be trained from random initialization rather than starting from pretrained model weights.

## Current stage

This repository is at the foundation stage. No capable assistant model has been trained yet. Early experiments will use tiny models to validate the training pipeline; these experiments are not expected to provide general-purpose assistant performance.

## Development principles

1. Build and test each component in small, reproducible steps.
2. Save checkpoints frequently, especially when using temporary free compute.
3. Document dataset sources, permissions, and licensing.
4. Measure model quality instead of claiming capability without evaluation.
5. Keep secrets, private data, datasets, and model checkpoints out of Git.

## Planned components

- Tokenizer and text processing
- Transformer model implementation
- Training and checkpointing
- Evaluation and generation
- Separate online and Android-oriented offline development paths

## Compute and cost

The project begins with a zero-budget approach. Free notebook GPUs may be used for small experiments when available, but their availability and usage limits can change. Training a highly capable general-purpose model from scratch requires substantial data, compute, engineering, and funding.

## License

A project license will be added after the intended reuse and distribution terms are decided.
