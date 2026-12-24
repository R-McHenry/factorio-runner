#!/bin/bash
# every layout, in the order they are pasted (the pole registry grows from one to the next)
cd "$(dirname "$0")"; export PYTHONPATH=..; rm -f out/poles.json
for s in $(cat order.txt); do python $s; done
