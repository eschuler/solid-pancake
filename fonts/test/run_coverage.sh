#!/bin/bash

# remove old coverage report
rm -rf ~/public_html/tests/htmlcov

# run unit tests
python -m coverage run --omit env.py -m unittest
echo

# generate coverage HTML documentation
python -m coverage report

