#!/bin/sh
# let a bench run on: pass.sh MINUTES FOLDER
cd "$(dirname "$0")/.."; python -c "
from run import *
g = Run('$2', log=False); g.go($1 * MIN); print('tick', g.tick, g.clock())"
