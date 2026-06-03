#!/usr/bin/env python3
"""Tokenize a text corpus and save as numpy arrays.
Useful for loading into training loops without re-tokenizing every time.
"""

import argparse
import numpy as np
import os
from tqdm import tqdm


def main():
    parser = argparse.ArgumentParser(description="Tokenize text corpus")
    parser.add_argument("--input", "-i", required=True, help="Input text file")
    parser.add_argument("--output", "-o", required=True, help="Output directory")
    parser.add_argument("--vocab-size", type=int, default=30000, help="Vocabulary size")
    parser.add_argument("--max-seq-len", type=int, default=512, help="Max sequence length")
    parser.add_argument("--tokenizer", choices=["wordpiece", "bpe", "simple"], default="simple",
                        help="Tokenizer type")
    parser.add_argument("--stride", type=int, default=256, help="Stride for sliding window")
    args = parser.parse_args()

    os.makedirs(args.output, exist_ok=True)

    with open(args.input, "r", encoding="utf-8") as f:
        text = f.read()

    print(f"Input: {len(text)} characters")

    if args.tokenizer == "simple":
        # simple word-level tokenization
        tokens = text.split()
        # build vocab
        from collections import Counter
        counter = Counter(tokens)
        vocab = {word: idx + 2 for idx, (word, _) in enumerate(counter.most_common(args.vocab_size - 2))}
        vocab["<PAD>"] = 0
        vocab["<UNK>"] = 1

        print(f"Vocabulary: {len(vocab)} tokens")

        # save vocab
        import json
        with open(os.path.join(args.output, "vocab.json"), "w") as f:
            json.dump(vocab, f)

        # tokenize
        token_ids = []
        for token in tokens:
            token_ids.append(vocab.get(token, 1))  # 1 = <UNK>

        # chunk into sequences
        sequences = []
        for i in range(0, len(token_ids) - args.max_seq_len + 1, args.stride):
            seq = token_ids[i:i + args.max_seq_len]
            sequences.append(seq)

        sequences = np.array(sequences, dtype=np.int32)
        print(f"Created {len(sequences)} sequences of length {args.max_seq_len}")

        # save
        np.save(os.path.join(args.output, "sequences.npy"), sequences)
        print(f"Saved to {os.path.join(args.output, 'sequences.npy')}")

    elif args.tokenizer == "bpe":
        try:
            from tokenizers import Tokenizer
            from tokenizers.models import BPE
            from tokenizers.trainers import BpeTrainer
            from tokenizers.pre_tokenizers import Whitespace

            tokenizer = Tokenizer(BPE(unk_token="<UNK>"))
            tokenizer.pre_tokenizer = Whitespace()
            trainer = BpeTrainer(vocab_size=args.vocab_size, special_tokens=["<PAD>", "<UNK>"])

            tokenizer.train(files=[args.input], trainer=trainer)
            tokenizer.save(os.path.join(args.output, "tokenizer.json"))

            # tokenize full text
            encoding = tokenizer.encode(text)
            token_ids = encoding.ids

            # chunk
            sequences = []
            for i in range(0, len(token_ids) - args.max_seq_len + 1, args.stride):
                sequences.append(token_ids[i:i + args.max_seq_len])

            sequences = np.array(sequences, dtype=np.int32)
            np.save(os.path.join(args.output, "sequences.npy"), sequences)
            print(f"Created {len(sequences)} sequences, saved tokenizer + numpy arrays")

        except ImportError:
            print("Need `tokenizers` library: pip install tokenizers")
            return

    else:
        print(f"Tokenizer '{args.tokenizer}' not implemented yet")
        return


if __name__ == "__main__":
    main()
