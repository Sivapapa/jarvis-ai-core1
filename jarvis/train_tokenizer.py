"""Train a SentencePiece tokenizer from an approved English + Tamil text corpus.

Expected input: data/train.txt (UTF-8, one or more documents).
This script does not download data and does not create training text.
"""

import argparse
from pathlib import Path

import sentencepiece as spm


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="data/train.txt")
    parser.add_argument("--prefix", default="checkpoints/jarvis-en-ta")
    parser.add_argument("--vocab-size", type=int, default=16000)
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.is_file():
        raise FileNotFoundError(
            f"{input_path} not found. Add a UTF-8 English + Tamil corpus only "
            "after checking its license and recording its source in data/manifest.csv."
        )

    text = input_path.read_text(encoding="utf-8")
    if len(text.strip()) < 10000:
        raise ValueError(
            "Corpus is too small for a useful tokenizer experiment. "
            "Prepare a larger, diverse, licensed corpus first."
        )

    tamil_chars = sum("\u0B80" <= char <= "\u0BFF" for char in text)
    latin_chars = sum(("A" <= char <= "Z") or ("a" <= char <= "z") for char in text)
    if tamil_chars == 0 or latin_chars == 0:
        raise ValueError(
            f"Both English and Tamil text are required. Found Tamil characters={tamil_chars}, "
            f"Latin letters={latin_chars}."
        )

    prefix = Path(args.prefix)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    spm.SentencePieceTrainer.train(
        input=str(input_path),
        model_prefix=str(prefix),
        model_type="bpe",
        vocab_size=args.vocab_size,
        character_coverage=0.9995,
        byte_fallback=True,
        pad_id=0,
        unk_id=1,
        bos_id=2,
        eos_id=3,
        pad_piece="<pad>",
        unk_piece="<unk>",
        bos_piece="<s>",
        eos_piece="</s>",
        normalization_rule_name="nmt_nfkc",
        input_sentence_size=0,
        shuffle_input_sentence=False,
    )

    print("Tokenizer training complete.")
    print(f"Model: {prefix}.model")
    print(f"Vocabulary: {prefix}.vocab")
    print(f"English letters checked: {latin_chars}")
    print(f"Tamil characters checked: {tamil_chars}")
    print("Note: this is a tokenizer test, not an AI model training run.")


if __name__ == "__main__":
    main()
