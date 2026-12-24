#!/bin/bash
# four seeds of pipe orders at once; the lightest ship's order is kept in order.txt
cd "$(dirname "$0")"; rm -f order.txt
for s in 1 2 3 4; do mkdir -p /tmp/w$s; cp ship.py hull.py /tmp/w$s/; rm -f /tmp/w$s/order.txt; (cd /tmp/w$s; SEED=$s python ship.py > show.txt 2>&1) & done; wait
b=$(for s in 1 2 3 4; do echo "$(grep -o '^[0-9]* tiles' /tmp/w$s/show.txt || echo 99999) $s"; done | sort -n | head -1 | awk '{print $NF}')
cp /tmp/w$b/order.txt . 2>/dev/null; cp /tmp/w$b/show.txt /tmp/show.txt; mkdir -p out; cp /tmp/w$b/out/ship.txt out/; tail -2 /tmp/show.txt | cut -c1-300
