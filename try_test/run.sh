#!/bin/bash
set -e

echo "Compiling BinarySearch.java..."
javac BinarySearch.java
echo "Running BinarySearch..."
java BinarySearch

echo "Compiling binary_search.java..."
javac binary_search.java
echo "Running binary_search..."
java binary_search
