#!/bin/sh
# lay the bench afresh, feed it, run it for $1 and look
cd "$(dirname "$0")/.."
python -c "import bench_rail as B, checks; print('clashes', checks.clashes(B.s))"
python lab/run_bench.py
python -c "
from gm import G
g=G('.game/scout'); print(g.lua(open('lab/feed_bench.lua').read()))"
(cd ..; timeout 90 python -m fk sim run ${1:-2m} --folder .game/scout | grep -v record)
python -c "
from gm import G
g=G('.game/scout'); print(g.lua(open('lab/look_bench.lua').read()))"
