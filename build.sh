#!/bin/bash
# Every layout file, in the order they need each other; works from an empty out/. *_standing.fkp were worked out once and are kept as built.
# The older variants the first Fulgora and ship plans paste (fulgora_a, _b, _c, _s) are not made here: they lie in out/ in git.
cd "$(dirname "$0")/.."; set -e; mkdir -p challenge/out; cp challenge/guard_standing.fkp challenge/out/guard.fkp; cp challenge/guard_far_standing.fkp challenge/out/guard_far.fkp; cp challenge/fulgora_standing.fkp challenge/out/fulgora_raw.fkp
python challenge/make_plant.py; python challenge/make_core.py --opening; python challenge/make_core.py; python challenge/make_core.py --guard
python challenge/make_black.py --guard; python challenge/make_blue.py --guard; python challenge/make_white.py --guard; python challenge/make_rust.py --guard; python challenge/make_north.py --guard; python challenge/make_east.py --guard; python challenge/make_field.py --guard; cp challenge/oil_standing.fkp challenge/out/oil_raw.fkp   # routed once by make_oil.py and kept: what stands in the game must not move
python challenge/make_all.py --guard --late; python challenge/make_guard2.py   # leave --late away for the plans before o6: it puts drills where the inner furnaces of the core stood
python challenge/make_station.py; python challenge/make_ship.py; python challenge/make_fulgora.py
