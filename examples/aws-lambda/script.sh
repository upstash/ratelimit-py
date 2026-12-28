#!/bin/bash
set -e

rm -rf dist lambda.zip
pip3 install --target ./dist upstash-ratelimit
cp main.py ./dist/lambda_function.py
(cd dist && zip -qr ../lambda.zip .)
