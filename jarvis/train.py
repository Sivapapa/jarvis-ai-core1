"""Train the tiny Jarvis model on a local UTF-8 text file."""

import argparse
import json
import random
from pathlib import Path

import torch

from jarvis.model import JarvisGPT


def load_data(path: Path, context_length: int, device: torch.device):
    if not path.exists():
        raise FileNotFoundError(
            f"Training file not found: {path}. Add a UTF-8 corpus as data/train.txt first."
        )
    text = path.read_text(encoding="utf-8")
    tokens = torch.tensor(list(text.encode("utf-8")), dtype=torch.long)
    if len(tokens) < context_length + 2:
        raise ValueError(
            f"Corpus is too small ({len(tokens)} bytes). Need at least {context_length + 2} bytes."
        )
    split = max(context_length + 1, int(len(tokens) * 0.9))
    split = min(split, len(tokens) - 1)
    return tokens[:split].to(device), tokens[split:].to(device)


def get_batch(data, batch_size: int, context_length: int, device: torch.device):
    if len(data) <= context_length:
        raise ValueError("Dataset split must contain more tokens than context_length.")
    starts = torch.randint(0, len(data) - context_length - 1, (batch_size,))
    x = torch.stack([data[i:i + context_length] for i in starts.tolist()])
    y = torch.stack([data[i + 1:i + context_length + 1] for i in starts.tolist()])
    return x.to(device), y.to(device)


@torch.no_grad()
def estimate_loss(model, train_data, valid_data, config, device):
    model.eval()
    results = {}
    for name, data in (("train", train_data), ("valid", valid_data)):
        losses = []
        for _ in range(config["eval_batches"]):
            x, y = get_batch(data, config["batch_size"], config["context_length"], device)
            _, loss = model(x, y)
            losses.append(loss.item())
        results[name] = sum(losses) / len(losses)
    model.train()
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/tiny.json")
    parser.add_argument("--data", default="data/train.txt")
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()

    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    random.seed(config["seed"])
    torch.manual_seed(config["seed"])
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    train_data, valid_data = load_data(Path(args.data), config["context_length"], device)

    model_keys = ("vocab_size", "context_length", "embedding_dim", "num_layers", "num_heads", "dropout")
    model_config = {key: config[key] for key in model_keys}
    model = JarvisGPT(**model_config).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=config["learning_rate"])
    checkpoint_path = Path("checkpoints/latest.pt")
    start_step = 0

    if args.resume and checkpoint_path.exists():
        checkpoint = torch.load(checkpoint_path, map_location=device, weights_only=False)
        if checkpoint["model_config"] != model_config:
            raise ValueError("Checkpoint model configuration does not match the selected config.")
        model.load_state_dict(checkpoint["model"])
        optimizer.load_state_dict(checkpoint["optimizer"])
        start_step = checkpoint["step"] + 1

    model.train()
    for step in range(start_step, config["max_steps"]):
        if step % config["eval_interval"] == 0:
            losses = estimate_loss(model, train_data, valid_data, config, device)
            print(f"step {step}: train loss {losses['train']:.4f}, valid loss {losses['valid']:.4f}")

        x, y = get_batch(train_data, config["batch_size"], config["context_length"], device)
        _, loss = model(x, y)
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()

        if (step + 1) % config["eval_interval"] == 0 or step + 1 == config["max_steps"]:
            checkpoint_path.parent.mkdir(parents=True, exist_ok=True)
            torch.save({
                "step": step,
                "model_config": model_config,
                "model": model.state_dict(),
                "optimizer": optimizer.state_dict(),
            }, checkpoint_path)
            print(f"Saved checkpoint to {checkpoint_path}")

    print(f"Training run finished on {device}. This is a tiny research experiment, not a capable assistant.")


if __name__ == "__main__":
    main()
