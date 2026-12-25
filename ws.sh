#!/bin/bash
# ws.sh UNIT NAME: a workshop (2, 3, 4) takes up another recipe while a play runs: its feeding hand is lifted, then out/_m_NAME.fkp laid
cd "$(dirname "$0")"; y=$((-128 + 5 * $1)); ./fg decon -23,$y,-23,$y | tail -1; sleep 2; ./fg paste challenge/out/_m_$2.fkp @0,0 ghosts | tail -1
