#!/bin/sh
# what the real game looks like now
cd "$(dirname "$0")/.."; python -c "
from gm import G
print(G('${2:-.game/main}').lua(open('lab/${1:-state}.lua').read()))"
