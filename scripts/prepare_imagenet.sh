#!/bin/bash
# Extract ImageNet ILSVRC2012 dataset
# Assumes you already downloaded the tars from https://image-net.org/
# Run from directory containing the tar files

set -e

DATA_DIR=${1:-"./imagenet"}
TRAIN_TAR="ILSVRC2012_img_train.tar"
VAL_TAR="ILSVRC2012_img_val.tar"

mkdir -p "$DATA_DIR/train" "$DATA_DIR/val"

# extract train
if [ -f "$TRAIN_TAR" ]; then
    echo "Extracting training set (this takes a while)..."
    cd "$DATA_DIR/train"
    tar xf "../../$TRAIN_TAR"

    # each class is a tar within the main tar, extract those too
    echo "Extracting per-class tars..."
    for tar_file in *.tar; do
        class_name="${tar_file%.tar}"
        mkdir -p "$class_name"
        tar xf "$tar_file" -C "$class_name"
        rm "$tar_file"
    done
    cd ../..
    echo "Training set done: $(find $DATA_DIR/train -type f | wc -l) images"
else
    echo "WARNING: $TRAIN_TAR not found, skipping training set"
fi

# extract val
if [ -f "$VAL_TAR" ]; then
    echo "Extracting validation set..."
    cd "$DATA_DIR/val"
    tar xf "../../$VAL_TAR"
    cd ../..
    echo "Validation set done"
else
    echo "WARNING: $VAL_TAR not found, skipping validation set"
fi

echo "Done. Structure:"
echo "  $DATA_DIR/train/<class_id>/image.JPEG"
echo "  $DATA_DIR/val/image.JPEG"
