#!/bin/bash
# writes every layout and plan again, in order (the pole and wire registers grow stage by stage), then checks technologies
cd "$(dirname "$0")"
for s in $(ls s[0-9]*.py | sort); do python "$s"; done
python techcheck.py
