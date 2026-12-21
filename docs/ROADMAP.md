# Jarvis roadmap

## Stage 1 — Foundation
- Establish a reproducible Python project.
- Implement and test a tiny Transformer from random initialization.
- Add dataset checks, checkpoint saving, and basic evaluation.

## Stage 2 — Data and experiments
- Build a documented, properly licensed corpus.
- Compare tokenizer designs and model sizes.
- Track training loss, validation loss, throughput, and generation quality.

## Stage 3 — Research-scale training
- Estimate compute and storage requirements before scaling.
- Add resumable distributed training and stronger evaluation.
- Do not describe a model as an assistant until it demonstrates the required capabilities.

## Stage 4 — Separate deployment paths
- Develop an online model and serving stack.
- Research a smaller offline model and Android inference runtime.
- Measure latency, memory, battery use, and quality on real devices.

Free cloud compute is useful for small experiments, not a guarantee of enough resources to train a competitive general-purpose model from scratch.
