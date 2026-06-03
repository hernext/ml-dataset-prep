#!/bin/bash
# Download and prepare CIFAR-10 and CIFAR-100 datasets
# Run from the directory where you want the data

set -e

DATA_DIR=${1:-"./data"}

echo "Creating directory: $DATA_DIR"
mkdir -p "$DATA_DIR"

# CIFAR-10
echo "Downloading CIFAR-10..."
wget -q https://www.cs.toronto.edu/~kriz/cifar-10-python.tar.gz -O "$DATA_DIR/cifar-10-python.tar.gz"
echo "Extracting CIFAR-10..."
tar -xzf "$DATA_DIR/cifar-10-python.tar.gz" -C "$DATA_DIR"
rm "$DATA_DIR/cifar-10-python.tar.gz"
echo "CIFAR-10 ready at $DATA_DIR/cifar-10-batches-py"

# CIFAR-100
echo "Downloading CIFAR-100..."
wget -q https://www.cs.toronto.edu/~kriz/cifar-100-python.tar.gz -O "$DATA_DIR/cifar-100-python.tar.gz"
echo "Extracting CIFAR-100..."
tar -xzf "$DATA_DIR/cifar-100-python.tar.gz" -C "$DATA_DIR"
rm "$DATA_DIR/cifar-100-python.tar.gz"
echo "CIFAR-100 ready at $DATA_DIR/cifar-100-python"

echo "Done! Both datasets in $DATA_DIR"
