#!/bin/bash
# Every layout file, in the order they need each other.
cd "$(dirname "$0")/.."; set -e
python challenge/make_plant.py; python challenge/make_core.py --opening; python challenge/make_core.py; python challenge/make_core.py --guard
python challenge/make_black.py --guard; python challenge/make_blue.py --guard; python challenge/make_white.py --guard; python challenge/make_oil.py --guard; python challenge/make_all.py --guard
