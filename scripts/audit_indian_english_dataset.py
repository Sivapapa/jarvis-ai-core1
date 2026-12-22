"""Read-only metadata audit for the Indian-accent Common Voice mirror.

This script streams at most 200 rows. It does not download/decode audio,
write dataset files, or modify any Jarvis model, tokenizer, corpus, or checkpoint.
"""

from collections import Counter
from itertools import islice

from datasets import Audio, load_dataset

DATASET_ID = "ishands/commonvoice-indian_accent"
LIMIT = 200


def split_top_level_commas(raw):
    """Split commas except those inside parentheses."""
    parts = []
    current = []
    depth = 0

    for char in raw or "":
        if char == "(":
            depth += 1
        elif char == ")":
            depth = max(0, depth - 1)

        if char == "," and depth == 0:
            part = "".join(current).strip()
            if part:
                parts.append(part)
            current = []
        else:
            current.append(char)

    part = "".join(current).strip()
    if part:
        parts.append(part)

    return parts


def is_india_label(label):
    value = label.strip().lower()
    return (
        value in {"indian", "indian english", "south indian"}
        or value.startswith("india and south asia")
    )


def main():
    print("READ-ONLY METADATA AUDIT:", DATASET_ID)
    print("Maximum rows:", LIMIT)

    dataset = load_dataset(DATASET_ID, split="train", streaming=True)
    if "audio" in dataset.features:
        dataset = dataset.cast_column("audio", Audio(decode=False))

    accent_counts = Counter()
    speaker_ids = set()
    rows = 0
    empty_transcripts = 0
    india_label_only = 0
    india_plus_other = 0
    no_india_label = 0
    examples = []

    for row in islice(dataset, LIMIT):
        rows += 1

        speaker = row.get("client_id")
        if speaker:
            speaker_ids.add(speaker)

        sentence = (row.get("sentence") or "").strip()
        if not sentence:
            empty_transcripts += 1

        raw_accents = (row.get("accents") or "").strip()
        labels = split_top_level_commas(raw_accents)
        accent_key = " | ".join(labels) if labels else "(no accent label)"
        accent_counts[accent_key] += 1

        india_labels = [label for label in labels if is_india_label(label)]
        other_labels = [label for label in labels if not is_india_label(label)]

        if not india_labels:
            no_india_label += 1
        elif other_labels:
            india_plus_other += 1
        else:
            india_label_only += 1

        if len(examples) < 5:
            examples.append({
                "accent_raw": raw_accents,
                "parsed_labels": labels,
            })

    print("\n--- AUDIT RESULTS ---")
    print("Rows inspected:", rows)
    print("Unique speaker IDs:", len(speaker_ids))
    print("Empty transcripts:", empty_transcripts)
    print("India/South Asia label only:", india_label_only)
    print("India/South Asia plus other labels:", india_plus_other)
    print("No India/South Asia label:", no_india_label)

    print("\nAccent label counts:")
    for label, count in accent_counts.most_common():
        print(f"  {label}: {count}")

    print("\nSample parsed labels:")
    for example in examples:
        print("  Raw:", example["accent_raw"])
        print("  Parsed:", example["parsed_labels"])

    print("\nAudit complete. No training data or model files were changed.")


if __name__ == "__main__":
    main()
