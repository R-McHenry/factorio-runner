#!/bin/bash
# Every layout file, in the order they need each other.
cd "$(dirname "$0")/.."; set -e
python challenge/make_plant.py; python challenge/make_core.py --opening; python challenge/make_core.py; python challenge/make_core.py --guard
python challenge/make_black.py --guard; python challenge/make_blue.py --guard; python challenge/make_white.py --guard; python challenge/make_rust.py --guard; python challenge/make_north.py --guard; python challenge/make_east.py --guard; python challenge/make_field.py --guard; cp challenge/oil_standing.fkp challenge/out/oil_raw.fkp   # routed once by make_oil.py and kept: what stands in the game must not move
python challenge/make_all.py --guard --late; python challenge/make_guard2.py; exit   # leave --late away for the plans before o6: it puts drills where the core's inner furnaces stood
