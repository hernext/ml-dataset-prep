#!/usr/bin/env python3
"""Split an image folder dataset into train/val/test sets.

Maintains directory structure for class labels.
Usage:
    python split_dataset.py --input ./all_images --output ./split --ratio 0.8 0.1 0.1
"""

import argparse
import os
import random
import shutil
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", "-i", required=True, help="Input directory with class subdirectories")
    parser.add_argument("--output", "-o", required=True, help="Output directory")
    parser.add_argument("--ratio", nargs=3, type=float, default=[0.8, 0.1, 0.1],
                        help="Train val test ratios (default: 0.8 0.1 0.1)")
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    args = parser.parse_args()

    # validate ratios
    ratio_sum = sum(args.ratio)
    if abs(ratio_sum - 1.0) > 0.01:
        print(f"Warning: ratios sum to {ratio_sum}, normalizing")
        args.ratio = [r / ratio_sum for r in args.ratio]

    random.seed(args.seed)

    train_r, val_r, test_r = args.ratio
    splits = ["train", "val", "test"]

    extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

    # process each class directory
    classes = [d for d in sorted(os.listdir(args.input))
               if os.path.isdir(os.path.join(args.input, d))]

    if not classes:
        print(f"No class directories found in {args.input}")
        return

    print(f"Found {len(classes)} classes: {classes[:10]}{'...' if len(classes) > 10 else ''}")

    total_counts = {"train": 0, "val": 0, "test": 0}

    for cls in classes:
        cls_dir = os.path.join(args.input, cls)
        files = [f for f in os.listdir(cls_dir)
                 if Path(f).suffix.lower() in extensions]
        random.shuffle(files)

        n = len(files)
        n_train = int(n * train_r)
        n_val = int(n * val_r)
        # rest goes to test
        n_test = n - n_train - n_val

        split_files = {
            "train": files[:n_train],
            "val": files[n_train:n_train + n_val],
            "test": files[n_train + n_val:],
        }

        for split in splits:
            split_dir = os.path.join(args.output, split, cls)
            os.makedirs(split_dir, exist_ok=True)

            for f in split_files[split]:
                src = os.path.join(cls_dir, f)
                dst = os.path.join(split_dir, f)
                shutil.copy2(src, dst)

            total_counts[split] += len(split_files[split])

        print(f"  {cls}: {n_train} train, {n_val} val, {n_test} test")

    print(f"\nTotal: train={total_counts['train']}, val={total_counts['val']}, test={total_counts['test']}")
    print(f"Output: {args.output}")


if __name__ == "__main__":
    main()
