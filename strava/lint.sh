#!/bin/bash

STRAVA_DIR=$( cd -- "$( dirname -- "$0" )" &> /dev/null && pwd)

black $STRAVA_DIR
flake8 $STRAVA_DIR --count --select=E9,F63,F7,F82 --show-source --statistics
flake8 $STRAVA_DIR --count --extend-ignore=E402 --max-complexity=10 --max-line-length=127 --statistics

