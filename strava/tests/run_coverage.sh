#!/bin/bash

# remove old coverage report
dest=~/public_html/tests/htmlcov/strava
rm -rf $dest

# run unit tests
python -m coverage erase
python -m coverage run -m unittest -vb
echo

# generate coverage HTML documentation
python -m coverage html --fail-under=100

# move to publicly accessible web interface
echo "Moving HTML files to $dest"
mv htmlcov $dest

