# ml-dataset-prep

Scripts for preparing image and text datasets for ML training. Not a framework, just useful utilities I keep reusing.

## What's here

### image/
- `resize_images.py` - batch resize images, handle aspect ratio stuff
- `split_dataset.py` - split image folder into train/val/test
- `filter_corrupt.py` - find and remove corrupt/empty images

### text/
- `clean_text.py` - basic text cleaning (unicode, whitespace, etc)
- `tokenize_corpus.py` - tokenize text files and save as numpy arrays
- `split_text.py` - split large text files into train/val chunks

### scripts/
- `prepare_cifar.sh` - download and extract CIFAR-10/100
- `prepare_imagenet.sh` - extract imagenet tar files (you need to download yourself)
- `count_classes.py` - count samples per class in an image folder

## Requirements

```
Pillow
numpy
tqdm
```

bash scripts need standard unix tools (wget, tar, etc)

## Usage

Most scripts have `--help`. Example:

```bash
python image/split_dataset.py --input ./all_images --output ./split --ratio 0.8 0.1 0.1
python image/resize_images.py --input ./raw --output ./resized --size 256 --keep-aspect
python text/clean_text.py --input raw.txt --output cleaned.txt
```

## Note

These are quick-and-dirty scripts. They work but aren't optimized for huge datasets. For millions of files you'd want something better.
