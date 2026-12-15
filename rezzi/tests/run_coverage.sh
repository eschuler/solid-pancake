#!/bin/bash

# remove old coverage report
rm -rf ~/public_html/tests/htmlcov

mkdir test-outputs

# run unit tests
python -m coverage run --omit env.py --omit fonts.py -m unittest -vb
echo

# generate coverage HTML documentation
python -m coverage html --fail-under=100

# move to publicly accessible web interface
echo "Moving HTML files to ~/public_html/tests"
mv htmlcov ~/public_html/tests/

rm -rf test-outputs

