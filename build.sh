#!/usr/bin/env bash
# Builds deployment zip for AWS Lambda (Python 3.12 runtime)
set -e
rm -rf build function.zip && mkdir build
pip install -r requirements.txt -t build --quiet
cp client.py handler.py build/
(cd build && zip -r ../function.zip . -q)
echo "created function.zip"
