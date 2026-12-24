#!/bin/sh
# machines and chests in a box: lab/box.sh x0 y0 x1 y1
cd "$(dirname "$0")/.."; sed "s/X0/$1/;s/Y0/$2/;s/X1/$3/;s/Y1/$4/" lab/box.lua > /tmp/box.lua; python -c "
from gm import G
print(G('${5:-.game/main}').lua(open('/tmp/box.lua').read()))"
