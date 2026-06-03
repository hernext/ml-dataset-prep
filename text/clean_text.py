#!/usr/bin/env python3
"""Basic text cleaning script. Strips unicode garbage, normalizes whitespace, etc."""

import argparse
import re
import unicodedata


def clean_text(text):
    """Apply various cleaning operations."""
    # normalize unicode
    text = unicodedata.normalize("NFKC", text)

    # remove control characters (except newline, tab)
    text = "".join(
        c for c in text
        if unicodedata.category(c) != "Cc" or c in "\n\t"
    )

    # collapse multiple spaces
    text = re.sub(r"[^\S\n]+", " ", text)

    # collapse multiple newlines
    text = re.sub(r"\n{3,}", "\n\n", text)

    # strip each line
    lines = [l.strip() for l in text.split("\n")]

    # remove empty lines at start/end
    text = "\n".join(lines).strip()

    return text


def main():
    parser = argparse.ArgumentParser(description="Clean text files")
    parser.add_argument("--input", "-i", required=True, help="Input text file")
    parser.add_argument("--output", "-o", required=True, help="Output text file")
    parser.add_argument("--min-length", type=int, default=0,
                        help="Remove lines shorter than this (0 = keep all)")
    parser.add_argument("--remove-urls", action="store_true",
                        help="Remove URLs from text")
    parser.add_argument("--lowercase", action="store_true",
                        help="Convert to lowercase")
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()

    original_len = len(text)
    text = clean_text(text)

    if args.remove_urls:
        text = re.sub(r"https?://\S+", "", text)

    if args.lowercase:
        text = text.lower()

    if args.min_length > 0:
        lines = text.split("\n")
        lines = [l for l in lines if len(l) >= args.min_length]
        text = "\n".join(lines)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"Cleaned: {args.input} -> {args.output}")
    print(f"Size: {original_len} -> {len(text)} chars ({len(text)/original_len*100:.1f}%)")


if __name__ == "__main__":
    main()
