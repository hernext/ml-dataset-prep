#!/usr/bin/env python3
"""Find and optionally remove corrupt/empty images in a directory."""

import argparse
import os
from pathlib import Path
from PIL import Image
from tqdm import tqdm


def check_image(path):
    """Check if image is valid. Returns (is_valid, error_msg)."""
    try:
        # check file size first
        if os.path.getsize(path) == 0:
            return False, "empty file"

        img = Image.open(path)
        img.verify()  # check for corruption

        # reopen after verify (PIL quirk)
        img = Image.open(path)
        if img.size[0] == 0 or img.size[1] == 0:
            return False, "zero-size image"

        # try to load pixels
        img.load()
        return True, None

    except Exception as e:
        return False, str(e)


def main():
    parser = argparse.ArgumentParser(description="Find corrupt images")
    parser.add_argument("--input", "-i", required=True, help="Directory to scan")
    parser.add_argument("--delete", action="store_true", help="Delete corrupt files")
    parser.add_argument("--move-to", default=None, help="Move corrupt files to this directory")
    args = parser.parse_args()

    extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tiff", ".gif"}

    # collect all images
    all_images = []
    for root, dirs, files in os.walk(args.input):
        for f in files:
            if Path(f).suffix.lower() in extensions:
                all_images.append(os.path.join(root, f))

    print(f"Scanning {len(all_images)} images...")

    corrupt = []
    for img_path in tqdm(all_images, desc="Checking"):
        valid, err = check_image(img_path)
        if not valid:
            corrupt.append((img_path, err))

    if not corrupt:
        print("No corrupt images found!")
        return

    print(f"\nFound {len(corrupt)} corrupt images:")
    for path, err in corrupt:
        print(f"  {path}: {err}")

    if args.delete:
        print(f"\nDeleting {len(corrupt)} files...")
        for path, _ in corrupt:
            os.remove(path)
        print("Done")

    elif args.move_to:
        os.makedirs(args.move_to, exist_ok=True)
        print(f"\nMoving {len(corrupt)} files to {args.move_to}...")
        for path, _ in corrupt:
            dst = os.path.join(args.move_to, os.path.basename(path))
            # handle name collisions
            if os.path.exists(dst):
                base, ext = os.path.splitext(dst)
                dst = f"{base}_{hash(path)}{ext}"
            os.rename(path, dst)
        print("Done")

    else:
        print("\nUse --delete or --move-to to take action")


if __name__ == "__main__":
    main()
