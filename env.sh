#!/usr/bin/env bash

SCRIPT_DIR=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd)
echo $SCRIPT_DIR

export PYTHONPATH=$PYTHONPATH:$SCRIPT_DIR/fonts
export PYTHONPATH=$PYTHONPATH:$SCRIPT_DIR/rezzi
export PYTHONPATH=$PYTHONPATH:$SCRIPT_DIR/strava

# silence token warnings from stravalib
export SILENCE_TOKEN_WARNINGS=true

