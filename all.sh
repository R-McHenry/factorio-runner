#!/bin/bash
# writes every layout and plan again, in order (the pole and wire registers grow stage by stage)
cd "$(dirname "$0")"; for s in s0[1-9].py s[1-9][0-9].py; do [ -f $s ] && python $s; done; true
python techcheck.py
