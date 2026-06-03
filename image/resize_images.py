#!/usr/bin/env python3
"""Resize images in a directory. Handles aspect ratio preservation."""

import argparse
import os
from pathlib import Path
from PIL import Image
from tqdm import tqdm


def resize_image(input_path, output_path, size, keep_aspect=True, quality=95):
    """Resize a single image."""
    try:
        img = Image.open(input_path).convert("RGB")

        if keep_aspect:
            # resize to fit within the target size, preserving aspect ratio
            img.thumbnail((size, size), Image.Resampling.LANCZOS)
        else:
            img = img.resize((size, size), Image.Resampling.LANCZOS)

        # save with same format or default to JPEG
        ext = Path(output_path).suffix.lower()
        if ext in (".jpg", ".jpeg"):
            img.save(output_path, "JPEG", quality=quality)
        elif ext == ".png":
            img.save(output_path, "PNG")
        elif ext == ".webp":
            img.save(output_path, "WEBP", quality=quality)
        else:
            img.save(output_path, "JPEG", quality=quality)

        return True
    except Exception as e:
        print(f"Error: {input_path}: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(description="Batch resize images")
    parser.add_argument("--input", "-i", required=True, help="Input directory")
    parser.add_argument("--output", "-o", required=True, help="Output directory")
    parser.add_argument("--size", "-s", type=int, default=256, help="Target size in pixels")
    parser.add_argument("--keep-aspect", action="store_true", default=True,
                        help="Preserve aspect ratio (default: True)")
    parser.add_argument("--no-keep-aspect", action="store_false", dest="keep_aspect")
    parser.add_argument("--quality", type=int, default=95, help="JPEG quality (1-100)")
    parser.add_argument("--format", choices=["jpg", "png", "webp"], default=None,
                        help="Convert to this format. Default: keep original")
    args = parser.parse_args()

    os.makedirs(args.output, exist_ok=True)

    # find all images
    extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tiff"}
    image_files = []
    for root, dirs, files in os.walk(args.input):
        for f in files:
            if Path(f).suffix.lower() in extensions:
                image_files.append(os.path.join(root, f))

    print(f"Found {len(image_files)} images in {args.input}")

    success = 0
    fail = 0

    for input_path in tqdm(image_files, desc="Resizing"):
        # preserve directory structure
        rel_path = os.path.relpath(input_path, args.input)

        if args.format:
            rel_path = str(Path(rel_path).with_suffix(f".{args.format}"))

        output_path = os.path.join(args.output, rel_path)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        if resize_image(input_path, output_path, args.size, args.keep_aspect, args.quality):
            success += 1
        else:
            fail += 1

    print(f"\nDone: {success} resized, {fail} failed")


if __name__ == "__main__":
    main()
