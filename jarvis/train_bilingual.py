"""Train the first tiny Jarvis bilingual LM using the SentencePiece tokenizer.

This is a pipeline-validation run from random initialization, not a capable assistant.
"""
import argparse
import json
import random
from pathlib import Path

import sentencepiece as spm
import torch

from jarvis.model import JarvisGPT


def load_token_sequences(text_path: Path, tokenizer_path: Path, validation_fraction: float, seed: int):
    if not text_path.is_file():
        raise FileNotFoundError(f"Training corpus not found: {text_path}")
    if not tokenizer_path.is_file():
        raise FileNotFoundError(f"SentencePiece model not found: {tokenizer_path}")

    lines = [line.strip() for line in text_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if len(lines) < 200:
        raise ValueError(f"Need at least 200 non-empty lines; found {len(lines)}.")

    rng = random.Random(seed)
    rng.shuffle(lines)
    split_at = max(1, min(len(lines) - 1, int(len(lines) * (1 - validation_fraction))))
    train_lines, valid_lines = lines[:split_at], lines[split_at:]

    tokenizer = spm.SentencePieceProcessor(model_file=str(tokenizer_path))
    eos_id = tokenizer.eos_id()

    def encode(lines_to_encode):
        ids = []
        for line in lines_to_encode:
            ids.extend(tokenizer.encode(line, out_type=int))
            ids.append(eos_id)
        return torch.tensor(ids, dtype=torch.long)

    train_ids, valid_ids = encode(train_lines), encode(valid_lines)
    if len(train_ids) < 1000 or len(valid_ids) < 100:
        raise ValueError("Encoded corpus is too small for this training experiment.")
    return train_ids, valid_ids, tokenizer.vocab_size(), len(train_lines), len(valid_lines)


def get_batch(data, batch_size, context_length, device):
    if len(data) <= context_length + 1:
        raise ValueError("Dataset split is too short for the selected context length.")
    starts = torch.randint(0, len(data) - context_length - 1, (batch_size,))
    x = torch.stack([data[i:i + context_length] for i in starts.tolist()]).to(device)
    y = torch.stack([data[i + 1:i + context_length + 1] for i in starts.tolist()]).to(device)
    return x, y


@torch.no_grad()
def evaluate(model, train_data, valid_data, config, device):
    model.eval()
    output = {}
    for name, data in (("train", train_data), ("valid", valid_data)):
        values = []
        for _ in range(config["eval_batches"]):
            x, y = get_batch(data, config["batch_size"], config["context_length"], device)
            _, loss = model(x, y)
            values.append(loss.item())
        output[name] = sum(values) / len(values)
    model.train()
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/bilingual_pilot.json")
    parser.add_argument("--data", default="data/train.txt")
    parser.add_argument("--tokenizer", default="checkpoints/jarvis-en-ta.model")
    parser.add_argument("--output", default="checkpoints/jarvis-bilingual-pilot.pt")
    args = parser.parse_args()

    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    random.seed(config["seed"])
    torch.manual_seed(config["seed"])
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(config["seed"])
        device = torch.device("cuda")
    else:
        device = torch.device("cpu")
        print("WARNING: CUDA is not available; this small pilot will run on CPU.")

    train_data, valid_data, vocab_size, train_lines, valid_lines = load_token_sequences(
        Path(args.data), Path(args.tokenizer), config["validation_fraction"], config["seed"]
    )
    print(f"Tokenizer vocabulary: {vocab_size}")
    print(f"Training lines: {train_lines}; validation lines: {valid_lines}")
    print(f"Training tokens: {len(train_data)}; validation tokens: {len(valid_data)}")
    print(f"Device: {device}")

    model_config = {
        "vocab_size": vocab_size,
        "context_length": config["context_length"],
        "embedding_dim": config["embedding_dim"],
        "num_layers": config["num_layers"],
        "num_heads": config["num_heads"],
        "dropout": config["dropout"],
    }
    model = JarvisGPT(**model_config).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=config["learning_rate"])
    model.train()

    for step in range(config["max_steps"]):
        if step % config["eval_interval"] == 0:
            losses = evaluate(model, train_data, valid_data, config, device)
            print(f"step {step}: train loss {losses['train']:.4f}, valid loss {losses['valid']:.4f}")
        x, y = get_batch(train_data, config["batch_size"], config["context_length"], device)
        _, loss = model(x, y)
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    torch.save({
        "step": config["max_steps"] - 1,
        "model_config": model_config,
        "model": model.state_dict(),
        "optimizer": optimizer.state_dict(),
        "tokenizer_path": str(args.tokenizer),
        "training_config": config,
    }, output)
    print(f"Saved bilingual pilot checkpoint: {output}")
    print("This is a tiny random-initialized research pilot, not a capable assistant.")


if __name__ == "__main__":
    main()
