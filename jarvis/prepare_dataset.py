"""Prepare a small English + Tamil text corpus from the documented CC0 pilot subset.

Downloads only a capped number of rows per language using Hugging Face streaming.
The raw dataset is saved locally and must not be committed to Git.
"""
import argparse
import csv
import re
from pathlib import Path

from datasets import load_dataset


DATASET_ID = "rony000013/indiccorpV2-5k"
LANGUAGE_CODES = {"en": "English", "ta": "Tamil"}


def clean_text(value: str) -> str:
    value = re.sub(r"\s+", " ", value).strip()
    return value


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples-per-language", type=int, default=5000)
    parser.add_argument("--output", default="data/train.txt")
    parser.add_argument("--manifest", default="data/manifest.csv")
    args = parser.parse_args()

    if args.samples_per_language < 100:
        raise ValueError("Use at least 100 samples per language for this pilot.")
    print(f"Streaming {DATASET_ID}; limit={args.samples_per_language} rows per language.")
    stream = load_dataset(DATASET_ID, split="train", streaming=True)

    collected = {"en": [], "ta": []}
    seen = {"en": set(), "ta": set()}
    for row in stream:
        code = row.get("code")
        if code not in collected or len(collected[code]) >= args.samples_per_language:
            if all(len(collected[c]) >= args.samples_per_language for c in collected):
                break
            continue
        text = clean_text(row.get("text") or "")
        if len(text) < 20 or text in seen[code]:
            continue
        seen[code].add(text)
        collected[code].append(text)
        if len(collected[code]) % 500 == 0:
            print(f"{LANGUAGE_CODES[code]}: {len(collected[code])} samples")

    for code, name in LANGUAGE_CODES.items():
        if len(collected[code]) < 100:
            raise RuntimeError(
                f"Only {len(collected[code])} {name} samples found. "
                "Stop and inspect the dataset schema/source; no corpus was written."
            )

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8") as handle:
        for code in ("en", "ta"):
            for line in collected[code]:
                handle.write(line + "\n")

    manifest = Path(args.manifest)
    manifest.parent.mkdir(parents=True, exist_ok=True)
    write_header = not manifest.exists()
    with manifest.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        if write_header:
            writer.writerow(["dataset_id", "subset", "language", "license_claim", "retrieved_utc", "sample_count", "notes"])
        from datetime import datetime, timezone
        retrieved = datetime.now(timezone.utc).isoformat()
        for code, name in LANGUAGE_CODES.items():
            writer.writerow([
                DATASET_ID, code, name, "CC0-1.0 (subset card claim)",
                retrieved, len(collected[code]),
                "Pilot subset; review upstream card and source provenance before production use."
            ])

    print(f"Saved {sum(map(len, collected.values()))} lines to {output}")
    print(f"English samples: {len(collected['en'])}")
    print(f"Tamil samples: {len(collected['ta'])}")
    print(f"Manifest: {manifest}")
    print("This is a small tokenizer pilot corpus, not enough to train a capable assistant.")


if __name__ == "__main__":
    main()
