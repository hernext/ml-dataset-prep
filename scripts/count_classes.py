#!/usr/bin/env python3
"""Count samples per class in an image folder dataset."""

import argparse
import os
from pathlib import Path
from collections import Counter


def main():
    parser = argparse.ArgumentParser(description="Count samples per class")
    parser.add_argument("--input", "-i", required=True, help="Image folder with class subdirectories")
    parser.add_argument("--sort", choices=["name", "count", "count-desc"], default="count-desc")
    args = parser.parse_args()

    extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tiff"}
    classes = {}

    for d in sorted(os.listdir(args.input)):
        dpath = os.path.join(args.input, d)
        if not os.path.isdir(dpath):
            continue

        count = sum(
            1 for f in os.listdir(dpath)
            if Path(f).suffix.lower() in extensions
        )
        if count > 0:
            classes[d] = count

    if not classes:
        print(f"No class directories found in {args.input}")
        return

    # sort
    if args.sort == "name":
        items = sorted(classes.items())
    elif args.sort == "count":
        items = sorted(classes.items(), key=lambda x: x[1])
    else:
        items = sorted(classes.items(), key=lambda x: x[1], reverse=True)

    total = sum(classes.values())
    print(f"Classes: {len(classes)}")
    print(f"Total samples: {total}")
    print(f"Avg per class: {total / len(classes):.1f}")
    print()

    for cls, count in items:
        pct = count / total * 100
        bar = "#" * int(pct / 2)
        print(f"  {cls:30s} {count:6d} ({pct:5.1f}%) {bar}")

    # show min/max imbalance
    min_cls = min(classes.values())
    max_cls = max(classes.values())
    print(f"\nMin: {min_cls}, Max: {max_cls}, Imbalance ratio: {max_cls/min_cls:.1f}x")


if __name__ == "__main__":
    main()
