#!/bin/bash

TEST_DIR=$( cd -- "$( dirname -- "$0" )" &> /dev/null && pwd)
REZZI_DIR=$(dirname $TEST_DIR)
echo $REZZI_DIR

black .
flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
flake8 . --count --extend-ignore=E402 --extend-exclude=get_season_bests.py --max-complexity=10 --max-line-length=127 --statistics

